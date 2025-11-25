import random

def simulate_zkp(trials=20, knows_password=False):
    success_count = 0

    for _ in range(trials):
        path_entered = random.choice(['A', 'B'])     # prover chooses a path
        challenge = random.choice(['A', 'B'])        # verifier challenges a path

        if knows_password:
            success = True   # Honest prover always succeeds
        else:
            # Malicious prover succeeds only if they guessed the correct path
            success = (path_entered == challenge)

        if success:
            success_count += 1

    success_probability = success_count / trials
    print(f"Successful responses: {success_count}/{trials}")
    print(f"Success probability: {success_probability:.2f}")

    return success_probability

# Run the simulation for a malicious prover
simulate_zkp(trials=20, knows_password=False)
