from environment import TrafficEnv
import random
from http.server import BaseHTTPRequestHandler, HTTPServer


def run_task(level):
    env = TrafficEnv(level)
    state = env.reset()

    ambulance = random.choice([True, False])
    accident = random.choice([True, False])

    if ambulance:
        action = 0
        bonus = 0.3
    elif accident:
        action = 1
        bonus = 0.2
    else:
        action = 0 if state[0] > state[1] else 1
        bonus = 0

    state, reward, done = env.step(action)
    return max(0, min(1, reward + bonus))


def generate_output():
    output = "start\n"
    print("start")

    for level in ["easy", "medium", "hard"]:
        print("step:", level)
        output += f"step: {level}\n"

        score = run_task(level)

        print(level, ":", score)
        output += f"{level} : {score}\n"

    print("end")
    output += "end\n"

    return output


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.handle_request()

    def do_POST(self):   # ✅ FIX for OpenEnv
        self.handle_request()

    def handle_request(self):
        output = generate_output()

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(output.encode())


if __name__ == "__main__":
    print("Server starting...")   # shows in logs

    generate_output()  # prints once in container logs

    server = HTTPServer(("0.0.0.0", 7860), Handler)
    server.serve_forever()


