from datetime import datetime
from pathlib import Path
from .config import WORKSPACE

def get_time(args: dict) -> str:
  now = datetime.now().astimezone()
  return f"{now:%A, %B %d, %Y at %I:%M:%S %p} ({now.tzname()})"

def in_workspace(p: str) -> Path:
  target = (WORKSPACE / p).resolve()
  if not target.is_relative_to(WORKSPACE):
    raise ValueError(f'"{p}" is outside the workspace folder')
  return target

def list_files(args: dict) -> str:
  WORKSPACE.mkdir(exist_ok=True)

  results = []
  for item in WORKSPACE.rglob("*"):
    results.append(item.relative_to(WORKSPACE).as_posix())
  if not results:
    return "(the workspace is empty)"
  return "\n".join(sorted(results))

def read_file(args: dict) -> str:
  return in_workspace(args["path"]).read_text(encoding="utf-8")

def write_file(args: dict) -> str:
  target = in_workspace(args["path"])
  contents = args["content"]

  target.parent.mkdir(parents=True, exist_ok=True)
  with open(target, mode="a", encoding="utf-8") as file:
    file.write(contents)
  return f"Wrote {len(contents)} characters to {args["path"]}"

TOOLS = [
  {
    "name": "get_time",
    "description": "Get the current local date, time and time zone",
    "input_schema": {"type": "object", "properties": {}},
  },
  {
    "name": "list_files",
    "description": "List all files in workspace",
    "input_schema": {"type": "object", "properties": {}},
  },
  {
    "name": "read_file",
    "description": "Read file",
    "input_schema": {
      "type": "object", 
      "properties": { 
        "path": {"type": "string", "description": "File path relative to the workspace, e.g. notes.txt"},
      },
      "required": ["path"],
    },
  },
  {
    "name": "write_file",
    "description": "Write to file",
    "input_schema": {
      "type": "object", 
      "properties": { 
        "path": {"type": "string", "description": "File path relative to the workspace, e.g. notes.txt"},
        "content": {"type": "string", "description": "The file contents to add"},
      },
      "required": ["path", "content"],
    },
  },
]

RUNNERS = {"get_time": get_time, "list_files": list_files, "read_file": read_file, "write_file": write_file}