#import "OOService.h"
#import "OOJob.h"
#include <errno.h>
#include <limits.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

NSString *OOResolvePath(NSString *path, NSString **error) {
  char buf[PATH_MAX];
  if (!realpath(path.stringByExpandingTildeInPath.fileSystemRepresentation, buf)) {
    if (error) *error = @(strerror(errno));
    return nil;
  }
  return @(buf);
}

// The absolute, ~-expanded form of a path that may not exist.
static NSString *Absolute(NSString *path) {
  NSString *p = path.stringByExpandingTildeInPath;
  if (!p.isAbsolutePath) p = [[NSFileManager defaultManager].currentDirectoryPath stringByAppendingPathComponent:p];
  return p.stringByStandardizingPath;
}

static BOOL IsWithin(NSString *path, NSString *root) {
  return [path isEqualToString:root] || [path hasPrefix:[root hasSuffix:@"/"] ? root : [root stringByAppendingString:@"/"]];
}

@implementation OOService {
  id<OOBackend> _backend;
}

- (instancetype)initWithBackend:(id<OOBackend>)backend {
  if ((self = [super init])) {
    _backend = backend;
    _pollInterval = 1;
    _resendInterval = 15;
    _settleTimeout = 30;
  }
  return self;
}

- (OOStatusReport *)reportOfResolved:(NSString *)path {
  OOStatus status;
  NSString *err;
  if (![_backend status:&status of:path error:&err]) return [OOStatusReport path:path error:err];
  return [OOStatusReport path:path status:status];
}

// YES for a path that does not exist but whose nearest existing ancestor is in a Dropbox folder:
// Dropbox has nothing to say about it (no status, no menu), whether it was deleted, never existed
// or is excluded by Selective Sync, so the caller can only be told where to look.
- (BOOL)isMissingInsideDropbox:(NSString *)path {
  NSString *p = Absolute(path);
  struct stat st;
  if (lstat(p.fileSystemRepresentation, &st) == 0 || errno != ENOENT) return NO;
  NSString *ancestor = nil;
  while (!ancestor && p.length > 1) {
    p = p.stringByDeletingLastPathComponent;
    ancestor = OOResolvePath(p, NULL);
  }
  if (!ancestor) return NO;
  for (NSString *root in [_backend roots]) {
    NSString *r = OOResolvePath(root, NULL);
    if (r && IsWithin(ancestor, r)) return YES;
  }
  return NO;
}

// Why a path did not resolve: realpath's reason, or the Selective Sync hint inside Dropbox.
- (NSString *)unresolved:(NSString *)path error:(NSString *)err {
  return [self isMissingInsideDropbox:path] ? OONotOnThisComputerError : err;
}

- (OOStatusReport *)statusOf:(NSString *)path {
  NSString *err;
  NSString *p = OOResolvePath(path, &err);
  if (p) return [self reportOfResolved:p];
  return [self isMissingInsideDropbox:path] ? [OOStatusReport notOnThisComputer:path] : [OOStatusReport path:path error:err];
}

- (OOStatusReport *)statusOf:(NSString *)path childLimit:(NSUInteger)limit {
  OOStatusReport *r = [self statusOf:path];
  BOOL isDir = NO;
  if (r.error || ![[NSFileManager defaultManager] fileExistsAtPath:r.path isDirectory:&isDir] || !isDir) return r;
  return [OOStatusReport path:r.path status:r.status children:[self childrenOf:r.path limit:limit]];
}

- (OOListing *)childrenOf:(NSString *)dir limit:(NSUInteger)limit {
  NSString *err;
  NSString *p = OOResolvePath(dir, &err);
  if (!p) return [OOListing error:[self unresolved:dir error:err]];
  NSError *e;
  NSArray *names = [[NSFileManager defaultManager] contentsOfDirectoryAtPath:p error:&e];
  if (!names) return [OOListing error:e.localizedDescription];
  NSMutableArray *entries = [NSMutableArray new];
  for (NSString *name in [names sortedArrayUsingSelector:@selector(localizedStandardCompare:)]) {
    // Dot files and the Finder's "Icon\r" folder-icon file are not user content.
    if ([name hasPrefix:@"."] || [name isEqualToString:@"Icon\r"]) continue;
    if (entries.count == limit) return [OOListing entries:entries truncated:YES];
    NSString *child = [p stringByAppendingPathComponent:name];
    BOOL isDir = NO;
    [[NSFileManager defaultManager] fileExistsAtPath:child isDirectory:&isDir];
    [entries addObject:[OOEntry name:name directory:isDir report:[self reportOfResolved:child]]];
  }
  return [OOListing entries:entries truncated:NO];
}

- (NSArray<OOApplyResult *> *)apply:(OOTarget)target
                              paths:(NSArray<NSString *> *)paths
                               wait:(BOOL)wait
                            timeout:(NSTimeInterval)timeout {
  OOApplyPolicy policy = {.target = target, .wait = wait, .resendInterval = _resendInterval};
  NSMutableArray<OOJob *> *jobs = [NSMutableArray new];
  for (NSString *path in paths) {
    NSString *err;
    NSString *p = OOResolvePath(path, &err);
    NSString *guard = (p && _enforceRoots) ? [self guardFor:p] : nil;
    [jobs addObject:guard ? [OOJob path:path failure:guard]
                          : p ? [OOJob unsent:p] : [OOJob path:path failure:[self unresolved:path error:err]]];
  }

  // Without wait, a path still syncing is held at most settleTimeout before it is pending.
  NSDate *deadline = [NSDate dateWithTimeIntervalSinceNow:wait ? timeout : MIN(timeout, _settleTimeout)];
  for (;;) {
    BOOL open = NO;
    for (NSUInteger i = 0; i < jobs.count; i++) {
      if (jobs[i].phase == OOJobFinal) continue;
      jobs[i] = [self poll:jobs[i] policy:policy];
      open = open || jobs[i].phase != OOJobFinal;
    }
    if (!open) break;
    if (deadline.timeIntervalSinceNow <= 0) {
      for (NSUInteger i = 0; i < jobs.count; i++) jobs[i] = [jobs[i] next:[OOJobEvent timedOut] policy:policy request:NULL];
      break;
    }
    [NSThread sleepForTimeInterval:MIN(_pollInterval, MAX(deadline.timeIntervalSinceNow, 0))];
  }

  NSMutableArray<OOApplyResult *> *results = [NSMutableArray new];
  for (OOJob *job in jobs) [results addObject:job.result];
  return results;
}

// Refusal reason for a resolved path that must not be changed: outside every Dropbox root the
// client reports, or a root itself (unless allowRoot).
- (NSString *)guardFor:(NSString *)resolved {
  NSArray<NSString *> *roots = [_backend roots];
  if (!roots.count) return @"Dropbox did not report its sync folders; refusing to change anything";
  for (NSString *root in roots) {
    NSString *r = OOResolvePath(root, NULL);
    if (!r) continue;
    if ([resolved isEqualToString:r]) return _allowRoot ? nil : @"refusing to change a whole Dropbox folder (use --allow-root)";
    if (IsWithin(resolved, r)) return nil;
  }
  return @"not inside a Dropbox sync folder";
}

// One status read, and the request it calls for.
- (OOJob *)poll:(OOJob *)job policy:(OOApplyPolicy)policy {
  OOStatus status;
  NSString *err;
  OOJobEvent *read = [_backend status:&status of:job.path error:&err] ? [OOJobEvent polledStatus:status at:[NSDate date]]
                                                                      : [OOJobEvent polledError:err];
  BOOL request = NO;
  job = [job next:read policy:policy request:&request];
  if (!request) return job;
  // Never evict what Dropbox has not settled: a file in error, locked, ignored or unmanaged may hold
  // changes that exist only on this Mac.
  if (policy.target == OOTargetOnlineOnly &&
      (status == OOStatusError || status == OOStatusIgnored || status == OOStatusLocked))
    return [OOJob path:job.path failure:[NSString stringWithFormat:@"status is %@; refusing to make online-only", OOStatusName(status)]];
  err = nil;
  OORequestResult answer = [_backend request:policy.target for:job.path error:&err];
  return [job next:[OOJobEvent answered:answer error:err at:[NSDate date]] policy:policy request:NULL];
}

@end
