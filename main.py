import matplotlib.pyplot as plt
import argparse

def collatz_sequence(n):
    sequence = []
    while n != 1:
        sequence.append(n)
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
    sequence.append(1)
    return sequence

def plot_collatz(n, sequence):
    plt.style.use('dark_background')
    plt.figure(figsize=(10, 6))

    plt.plot(sequence, marker='o', color='cyan')
    plt.title(f'Collatz Sequence for n={n}', fontsize=16)
    plt.xlabel('Step', fontsize=14)
    plt.ylabel('Value', fontsize=14)
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    # plt.yscale('log')

    filename = f'collatz_{n}.png'
    plt.savefig(filename, bbox_inches='tight')
    print(f'Collatz sequence for n={n} saved as {filename}')
    plt.show()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate and plot the Collatz sequence for a given integer n.')
    parser.add_argument('n', type=int, help='The starting integer for the Collatz sequence')
    args = parser.parse_args()

    if args.n < 1:
        print("Please enter a positive integer greater than 0.")
    else:
        seq = collatz_sequence(args.n)
        plot_collatz(args.n, seq)