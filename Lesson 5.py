import random

def approximate_pi():
    try:
        N = int(input("How many random points should be generated? "))
        if N <= 0:
            print("Please enter a number greater than 0.")
            return
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    n = 0  

    for _ in range(N):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        if x**2 + y**2 < 1:
            n += 1

    pi_approx = 4 * n / N
    
    print(f"Approximated value of pi using {N} points is: {pi_approx}")

if __name__ == "__main__":
    approximate_pi()