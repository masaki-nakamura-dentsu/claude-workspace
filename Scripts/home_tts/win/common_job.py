import json, sys
def load():
    return json.load(open(sys.argv[1], encoding="utf-8"))
