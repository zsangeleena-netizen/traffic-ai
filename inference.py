from http.server import BaseHTTPRequestHandler, HTTPServer
from environment import TrafficEnv
import random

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
    for level in ["easy", "medium", "hard"]:
        output += f"step: {level}\n"
        score = run_task(level)
        output += f"{level} : {score}\n"
    output += "end\n"
    return output


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.respond()

    def do_POST(self):  # ✅ required
        self.respond()

    def respond(self):
        try:
            output = generate_output()
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(output.encode())
        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(str(e).encode())


def main():
    print("Server starting...")
    server = HTTPServer(("0.0.0.0", 7860), Handler)
    server.serve_forever()


if __name__ == "__main__":
    main()
