import pandas as pd

def main():
    # 1. Load the CSV into a DataFrame
    df = pd.read_csv('data/student_performance.csv')

    # 2. Print the first five rows
    print("--- First 5 Rows ---")
    print(df.head())

    # 3. Print the number of rows and columns
    # df.shape returns a tuple: (rows, columns)
    print(f"\nRows: {df.shape[0]}, Columns: {df.shape[1]}")

    # 4. Display the column names
    print(f"\nColumns: {list(df.columns)}")

    # 5. Check whether the dataset contains missing values
    print("\nMissing values per column:")
    print(df.isnull().sum())

    # 6. Calculate the average Final_Score
    avg_score = df['Final_Score'].mean()
    print(f"\nAverage Final Score: {avg_score:.2f}")

    # 7. Find the student with the highest Final_Score
    # idxmax() finds the index of the highest score, loc[] gets the student's name
    best_student = df.loc[df['Final_Score'].idxmax(), 'Student']
    print(f"Student with highest Final Score: {best_student}")

    # 8. Create a new column: Improvement = Final_Score - Previous_Score
    df['Improvement'] = df['Final_Score'] - df['Previous_Score']

    # 9. Display only students with attendance >= 80
    print("\n--- Students with Attendance >= 80 ---")
    print(df[df['Attendance'] >= 80])

    # 10. Sort the DataFrame by Final_Score in descending order
    df_sorted = df.sort_values(by='Final_Score', ascending=False)

    # 11. Save the processed DataFrame as a new CSV (index=False prevents saving row numbers)
    df_sorted.to_csv('data/processed_student_performance.csv', index=False)
    print("\nProcessed data saved to 'data/processed_student_performance.csv'")

if __name__ == "__main__":
    main()
