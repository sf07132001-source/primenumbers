from fastapi import FastAPI

app = FastAPI()

@app.get("/primes/{ceiling}")
async def run_prime_generator(ceiling: int):
    
    primes = []
    for i in range(2, ceiling + 1):
        is_prime = True
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(i)
    return {"primes": primes}