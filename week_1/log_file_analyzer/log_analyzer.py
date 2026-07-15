# log_analyzer.py
import re
from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict

# sample log format (apache/nginx style):
# 127.0.01 - - [10/Oct/2020:13:55:36 +0000] "GET /index.html HTTP/1.1" 200 2326
LOG_PATTERN = re.compile(
    r'(\d+\.\d+\.\d+\.\d+)'   # IP
    r' - - '
    r'\[(.+?)\]'               # datetime
    r' "(\w+) (.+?) HTTP/\d+\.\d+"'  # method, path
    r' (\d+)'                  # status code
    r' (\d+|-)'                # response size
)

def parse_log_line(line):
    match = LOG_PATTERN.match(line)
    if not match:
        return None
    
    ip, dt_str, method, path, status, size = match.groups()
    return {
        "ip": ip,
        "datetime": dt_str,
        "method": method,
        "path": path,
        "status": int(status),
        "size": int(size) if size != '-' else 0
    }

def analyze_log_file(log_file_path):
    log_file = Path(log_file_path)
    if not log_file.exists():
        raise FileNotFoundError(f"Log file not found: {log_file_path}")

    stats = {
        "total_requests": 0,
        "parsed_requests": 0,
        "status_codes": Counter(),
        "methods": Counter(),
        "top_ips": Counter(),
        "top_paths": Counter(),
        "error_paths":Counter(),
        "total_bytes": 0,
    }

    with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
           line = line.strip()
           if not line:
               continue
           
           stats["total_requests"] += 1
           entry = parse_log_line(line)
           if entry is None:
               continue

           stats["parsed_requests"] += 1
           stats["status_codes"][entry["status"]] += 1
           stats["methods"][entry["method"]] += 1
           stats["top_paths"][entry["path"]] += 1
           stats["top_ips"][entry["ip"]] += 1
           stats["total_bytes"] += entry["size"]

           if entry["status"] >= 400:
               stats["error_paths"][entry["path"]] += 1

    return stats

def generate_report(stats, output_file = "report.txt"):
    lines = []
    lines.append("=" * 60)
    lines.append("  LOG FILE ANALYSIS REPORT")
    lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 60)

    lines.append(f"\n📊 SUMMARY")
    lines.append(f"  Total requests:  {stats['total_requests']:,}")
    lines.append(f"  Parsed OK:       {stats['parsed_requests']:,}")
    lines.append(f"  Total data sent: {stats['total_bytes'] / 1024 / 1024:.2f} MB")

    error_count = sum(
        v for k, v in stats["status_codes"].items() if k >= 400
    )

    if stats["parsed_requests"] > 0:
        error_rate = error_count / stats["parsed_requests"] * 100
        lines.append(f"  Error rate:      {error_rate:.1f}%")
    
    lines.append("\n📈 STATUS CODES")
    for code,count in sorted(stats["status_codes"].items()):
        bar = "█" * min(count, 40)
        lines.append(f"  {code}  {count:>6,}  {bar}")
    
    lines.append(f"\n🔧 HTTP METHODS")
    for method, count in stats["methods"].most_common():
        lines.append(f"  {method:<8} {count:>6,}")
    
    lines.append(f"\n🔥 TOP 10 PATHS")
    for path, count in stats["top_paths"].most_common(10):
        lines.append(f"  {count:>6,}  {path}")
    
    lines.append(f"\n🌍 TOP 10 IPs")
    for ip, count in stats["top_ips"].most_common(10):
        lines.append(f"  {count:>6,}  {ip}")
    
    if stats["error_paths"]:
        lines.append(f"\n❌ TOP ERROR PATHS (4xx/5xx)")
        for path, count in stats["error_paths"].most_common(10):
            lines.append(f"  {count:>6,}  {path}")
    
    lines.append("\n" + "=" * 60)
    
    report = "\n".join(lines)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(report)
    print(f"\n✅ Report saved to {output_file}")

def create_sample_log(output_path="sample.log", num_lines=100):
    import random
    
    ips = ["192.168.1.1", "10.0.0.5", "172.16.0.10", "203.0.113.42", "198.51.100.7"]
    paths = ["/api/users", "/api/products", "/api/orders", "/api/login",
             "/api/missing", "/api/admin", "/", "/static/app.js"]
    methods = ["GET"] * 7 + ["POST"] * 2 + ["DELETE"]  # weighted
    statuses = [200] * 60 + [201] * 10 + [404] * 15 + [500] * 10 + [401] * 5

    with open(output_path, "w", encoding="utf-8") as f:
        for _ in range (num_lines):
            ip=random.choice(ips)
            method = random.choice(methods)
            path = random.choice(paths)
            status = random.choice(statuses)
            size = random.randint(200, 5000) if status < 400 else random.randint(50, 300)
            dt = datetime.now().strftime("%d/%b/%Y:%H:%M:%S +0000")
            f.write(f"{ip} - - [{dt}] \"{method} {path} HTTP/1.1\" {status} {size}\n")
        
        print(f"Sample log file created at {output_path} with {num_lines} lines.")

if __name__ == "__main__":
    import sys
    
    script_dir = Path(__file__).parent
    
    if len(sys.argv) < 2 or sys.argv[1] == "sample":
        log_file = script_dir / "sample.log"
        create_sample_log(output_path=log_file)
    else:
        log_file = sys.argv[1]
    
    try:
        print(f"Analyzing: {log_file}\n")
        stats = analyze_log_file(log_file)
        
        report_file = script_dir / "report.txt"
        generate_report(stats, output_file=report_file)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)