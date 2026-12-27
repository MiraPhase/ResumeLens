"""Write a tiny synthetic Codex CLI session next to this file. No user logs are opened."""
import datetime as dt
import json
from pathlib import Path

SESSION = "00000000-0000-4000-8000-000000000111"

def example(now):
    def stamp(seconds):
        return dt.datetime.fromtimestamp(now - seconds, dt.timezone.utc).isoformat()
    def response(ago, key, n, c, model="test-model"):
        return {"timestamp":stamp(ago), "type":"token_usage_record", "payload":{
            "thread_id":SESSION, "response_id":key, "model":model,
            "usage":{"input_tokens":n,"cached_input_tokens":c}}}
    initial = response(32100, "demo-initial", 252400, 251400)
    resume = response(300, "demo-resume", 253400, 6520)
    mirror = {"timestamp":stamp(299), "type":"event_msg","payload":{
        "type":"token_count","info":{"last_token_usage":dict(resume["payload"]["usage"]),
        "total_token_usage":{"input_tokens":505800}}}}
    return [
        {"type":"session_meta","payload":{"id":SESSION,"cwd":"synthetic-demo","source":"cli"}},
        initial, dict(initial), resume, mirror, response(60,"demo-next",255000,253000)
    ]

if __name__ == "__main__":
    target = Path(__file__).with_name("rollout-resumelens-demo.jsonl")
    now = int(dt.datetime.now(dt.timezone.utc).timestamp())
    with target.open("x", encoding="utf-8") as stream:
        for item in example(now):
            stream.write(json.dumps(item) + "\n")
    print(target.name, "-> 3 unique responses, 1 drop, 246880 uncached input tokens")
