"""Offline cabinet of pointless machines. Python 3.10+."""
import argparse
import json
import random
import sys
from pathlib import Path

CATALOG = Path(__file__).with_name("data") / "projects.json"
VERSION = "0.1.0"


def search(query):
    projects = json.loads(CATALOG.read_text(encoding="utf-8"))["projects"]
    return [p for p in projects if query.casefold() in " ".join(
        p[k] for k in ("repository", "category", "behavior")).casefold()]


def execute(name, args):
    if name not in TOOLS or not isinstance(args, dict):
        raise ValueError("Unknown tool or invalid arguments")
    allowed = TOOLS[name]["inputSchema"]["properties"]
    if args.keys() - allowed.keys():
        raise ValueError("Unexpected argument")
    if name == "browse":
        query = args.get("query", "")
        if not isinstance(query, str) or len(query) > 160:
            raise ValueError("Use a query of up to 160 characters")
        matches = search(query)
        if not query and matches:
            matches = [random.choice(matches)]
        return "\n".join(f"{p['repository']} · {p['category']}\n"
                         f"{p['behavior']}\n{p['url']} [{p['status']}]"
                         for p in matches) or "No matches. Try coffee."
    if name == "do_nothing":
        return "Work completed: 0. No changes were made."
    n = args.get("number")
    if type(n) is not int or abs(n) > 10**12:
        raise ValueError("Supply an integer between -10^12 and 10^12")
    if name == "is_thirteen":
        return f"Is {n} thirteen? {'Yes' if n == 13 else 'No'}."
    if name == "even_review":
        return "Even number. I cannot even." if n % 2 == 0 else "Odd. Approved."
    return "\n".join(execute(tool, {} if tool == "do_nothing" else args)
                     for tool in ("is_thirteen", "even_review", "do_nothing"))


def schema(description, field=None):
    properties = {}
    if field == "number":
        properties[field] = dict(type="integer", minimum=-10**12, maximum=10**12)
    elif field:
        properties[field] = dict(type="string", maxLength=160)
    return dict(description=description, inputSchema=dict(
        type="object", properties=properties, additionalProperties=False,
        required=["number"] if field == "number" else []))


TOOLS = {
    "browse": schema("Search the local catalog. Omit query for a surprise.", "query"),
    "is_thirteen": schema("Determine whether an integer is thirteen.", "number"),
    "even_review": schema("A fictional committee rejects even numbers.", "number"),
    "do_nothing": schema("Issue a receipt for zero work."),
    "ceremony": schema("Run all three pointless checks in order.", "number"),
}


def handle(req):
    def error(code, message, rid=None):
        return dict(jsonrpc="2.0", id=rid, error=dict(code=code, message=message))

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0" or (
            not isinstance(req.get("method"), str)) or (
            "id" in req and type(req["id"]) not in (str, int)):
        return error(-32600, "Invalid Request")
    if "id" not in req:
        return None
    rid, method, params = req["id"], req["method"], req.get("params", {})
    if not isinstance(params, dict):
        return error(-32602, "Invalid params", rid)
    if method == "initialize":
        result = dict(protocolVersion="2025-06-18", capabilities={"tools": {}},
                      serverInfo=dict(name="awesome-useless", version=VERSION))
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = dict(tools=[dict(name=k, **v) for k, v in TOOLS.items()])
    elif method == "tools/call":
        name = params.get("name")
        if not isinstance(name, str) or name not in TOOLS:
            return error(-32602, "Unknown tool", rid)
        try:
            message = execute(name, params.get("arguments", {}))
            failed = False
        except ValueError as exc:
            message, failed = str(exc), True
        result = dict(content=[dict(type="text", text=message)], isError=failed)
    else:
        return error(-32601, "Method not found", rid)
    return dict(jsonrpc="2.0", id=rid, result=result)


def serve():
    for line in sys.stdin.buffer:
        try:
            response = handle(json.loads(line.decode("utf-8")))
        except (ValueError, RecursionError):
            response = dict(jsonrpc="2.0", id=None, error=dict(code=-32700, message="Parse error"))
        if response is not None:
            print(json.dumps(response), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("mcp")
    commands.add_parser("browse").add_argument("query", nargs="?", default="")
    commands.add_parser("ceremony").add_argument("number", type=int, nargs="?", default=13)
    args = vars(parser.parse_args())
    command = args.pop("command")
    if command == "mcp":
        return serve()
    try:
        print(execute(command or "ceremony", args if command else {"number": 13}))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
