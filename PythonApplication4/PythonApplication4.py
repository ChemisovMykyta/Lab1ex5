import time
import random

def main():
    sizes = [1000, 10000, 50000]
    
    print("=== Performance comparison ===")
    print("n        List search   Set search   List unique   Set unique")
    print("-" * 65)
    
    for n in sizes:
        data = [random.randint(1, n*2) for _ in range(n)]
        item = data[n//2]
        
        lst = list(data)
        st = set(data)
        
        start = time.time()
        for _ in range(1000):
            _ = item in lst
        list_search = (time.time() - start) * 1000
        
        start = time.time()
        for _ in range(1000):
            _ = item in st
        set_search = (time.time() - start) * 1000
        
        start = time.time()
        unique_list = []
        for x in data:
            if x not in unique_list:
                unique_list.append(x)
        list_unique = (time.time() - start) * 1000
        
        start = time.time()
        _ = set(data)
        set_unique = (time.time() - start) * 1000
        
        print(f"{n:<8} {list_search:10.3f}   {set_search:10.3f}   {list_unique:10.3f}   {set_unique:10.3f} ms")
    
    print("\nConclusion: Set is much faster.")


if __name__ == "__main__":
    main()