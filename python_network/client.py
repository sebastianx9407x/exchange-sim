import argparse
import subprocess


def main():
    parser = argparse.ArgumentParser(
        prog="server",
        description="server process",
    )

    parser.add_argument("server_ip")
    args = parser.parse_args()
    server_ip = args.server_ip

    proc = None
    try:
        proc = subprocess.Popen(["sudo", "ping", server_ip])
    except KeyboardInterrupt as e:
        print(e)
    finally:
        if proc is not None:
            try:
                proc.wait(timeout=1)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            finally:
                proc = None


if __name__ == "__main__":
    main()
