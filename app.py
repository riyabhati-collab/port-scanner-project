
from flask import Flask, render_template, request
import socket
import ipaddress

app = Flask(__name__)

# Ports to check on your own computer
PORTS = [22, 80, 443, 5000, 8000]


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        ip = request.form.get("ip", "").strip()

        try:
            address = ipaddress.ip_address(ip)

            if not address.is_loopback:
                result = "For this demo, only localhost (127.0.0.1) is allowed."

            else:
                result = f"Scan Results for {ip}\n\n"

                for port in PORTS:
                    sock = socket.socket(
                        socket.AF_INET,
                        socket.SOCK_STREAM
                    )
                    sock.settimeout(0.3)

                    status = sock.connect_ex((ip, port))

                    if status == 0:
                        result += f"Port {port}: OPEN\n"
                    else:
                        result += f"Port {port}: CLOSED\n"

                    sock.close()

        except ValueError:
            result = "Invalid IP address. Please enter a valid IP."

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
