import socket
import requests
from bs4 import BeautifulSoup
import threading

print_lock = threading.Lock()

def port_scanner(ip,port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout()
    try:
        responce = s.connect_ex((ip,port))
        with print_lock:
            if responce == 0:
                print(f"Port {port} is open")
            else:
                print(f"Port {port} is close")
    except:
        print("Port is not connected(Time out)")

    try:
        banner = s.recv(1024).decode(errors="ignore").strip()
        with print_lock:
            print(f"Banner of port {port}: {banner}")
    except:
        with print_lock:    
            print(f"There is no banner!")
    s.close()
    

def web_recon(url):
    try:
        responce = requests.get(url, timeout=5,headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"})
        
        print(f"Status Code: {responce.status_code}")
        print(f"Server Name: {responce.headers.get('Server','Unknown')}")
        

        soup = BeautifulSoup(responce.text,'html.parser' )
        links = soup.find_all("a")
        print(f"Total working links  {len(links)}")
        for link in links:
            href= link.get('href')
            if href and href.startswith('https://'):
                print(href)
            else:
                print(f"Link with out href: {link}")
        forms = soup.find_all('form')
        for form in forms:
            print(f"Action: {form.get('action')}")
            print(f"Method: {form.get('method')}")

            inputs = form.find_all('input')
            for inp in inputs:
                print(f"name = {inp.get('name')}, type={inp.get('type')}, value = {inp.get('value')}")
        robots = requests.get(url+"/robots.txt", timeout=5)
        print(f"Robots.txt:\n\t{robots.text}")
    except requests.exceptions.ConnectionError:
        print("Connection Error")
    except requests.exceptions.Timeout:
        print("Time is Up!")
    except:
        print("Invalid url")

def main():
    url = input("Enter url: ")
    ip = input("Enter ip: ")
    vulnerable_ports = [
    20, 21, 22, 23, 25, 53, 80, 88, 110, 111,
    135, 137, 139, 143, 443, 445, 465, 514, 587,
    636, 993, 995, 1080, 1433, 1521, 2049, 2375,
    2376, 3000, 3306, 3389, 4443, 5000, 5432, 5601,
    5900, 5985, 5986, 6379, 7001, 8000, 8080, 8443,
    8888, 9000, 9090, 9200, 27017, 27018
    ]
    Threads = []
    try:
        for port in vulnerable_ports:
            t = threading.Thread(target=port_scanner, args=(ip,port))
            t.start()
        
            Threads.append(t)
        for t in Threads:
            t.join()
    except Exception as e:
        print(f"Error: {e}")
        
    web_recon(url)

if __name__ = "__main__":
    main()

