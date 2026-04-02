import os
import sys

os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("PYTHONUTF8", "1")

for stream_name in ("stdout", "stderr"):
    stream = getattr(sys, stream_name, None)
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

import app


def main():
    app.init_database_safely()
    app.db_instance.init_database()
    app.create_translation_files()
    app.ensure_database_columns()
    app.app.run(debug=False, host="127.0.0.1", port=5000)


if __name__ == "__main__":
    main()
