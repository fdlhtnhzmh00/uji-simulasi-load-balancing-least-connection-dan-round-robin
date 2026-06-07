import requests
import concurrent.futures
import time
from collections import Counter

URL = "http://localhost:8080/book-ticket"
TOTAL_REQUESTS = 1000
CONCURRENT_USERS = 50

def send_request(req_id):
    try:
        start_time = time.time()
        response = requests.get(URL, timeout=5)
        duration = time.time() - start_time
        
        if response.status_code == 200:
            data = response.json()
            return data.get('server', 'Unknown'), duration
        return "Failed", duration
    except Exception as e:
        return "Error", 0

def main():
    print(f"Memulai pengujian war tiket dengan {TOTAL_REQUESTS} requests ({CONCURRENT_USERS} concurrent users)...")
    results = []
    durations = []
    
    start_total = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=CONCURRENT_USERS) as executor:
        futures = [executor.submit(send_request, i) for i in range(TOTAL_REQUESTS)]
        for future in concurrent.futures.as_completed(futures):
            server, duration = future.result()
            results.append(server)
            durations.append(duration)

    total_time = time.time() - start_total
    
    # Hitung distribusi request
    distribution = Counter(results)
    
    print("\n=== HASIL PENGUJIAN ===")
    print(f"Total Waktu Eksekusi : {total_time:.2f} detik")
    print(f"Rata-rata Waktu Respon: {sum(durations)/len(durations):.4f} detik")
    print("\nDistribusi Beban per Node:")
    for server, count in distribution.items():
        print(f"- {server} : {count} requests")

if __name__ == "__main__":
    main()