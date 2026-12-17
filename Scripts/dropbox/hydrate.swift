import Foundation
// NSFileCoordinator で読み込みを調整してオンライン専用ファイルを実体化する(画面表示なし)
for p in CommandLine.arguments.dropFirst() {
  var err: NSError?
  NSFileCoordinator().coordinate(readingItemAt: URL(fileURLWithPath: p), options: [], error: &err) { u in
    let n = (try? Data(contentsOf: u))?.count ?? -1; print(n, (p as NSString).lastPathComponent)
  }
  if let e = err { print("ERR", e.localizedDescription) }
}
