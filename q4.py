import numpy as np

def main():
    # Create hardcoded NumPy arrays (mock data for Q4)
    hours = np.array([5.5, 3.0, 8.0, 2.5, 6.5])
    attendance = np.array([85, 75, 95, 60, 80])
    prev_scores = np.array([70, 60, 85, 50, 75])
    final_scores = np.array([88, 65, 92, 55, 81])

    # 1. Print the shape and data type of each array
    print(f"Hours: shape={hours.shape}, dtype={hours.dtype}")
    print(f"Attendance: shape={attendance.shape}, dtype={attendance.dtype}")
    print(f"Previous Scores: shape={prev_scores.shape}, dtype={prev_scores.dtype}")
    print(f"Final Scores: shape={final_scores.shape}, dtype={final_scores.dtype}")

    # 2. Find the mean final score
    print(f"\nMean final score: {np.mean(final_scores)}")

    # 3. Find the maximum and minimum final score
    print(f"Max final score: {np.max(final_scores)}")
    print(f"Min final score: {np.min(final_scores)}")

    # 4. Find the standard deviation of final scores
    print(f"Standard deviation: {np.std(final_scores):.2f}")

    # 5. Add 5 bonus marks to every final score
    bonus_scores = final_scores + 5
    print(f"\nScores with bonus: {bonus_scores}")

    # 6. Create a Boolean array showing which students scored at least 75
    passed_boolean = final_scores >= 75
    print(f"Boolean array (>= 75): {passed_boolean}")

    # 7. Use Boolean indexing to print only the scores >= 75
    passed_scores = final_scores[passed_boolean]
    print(f"Scores >= 75: {passed_scores}")

if __name__ == "__main__":
    main()
