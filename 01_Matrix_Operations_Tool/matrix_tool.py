import numpy as np


def get_matrix(name="Matrix"):
  """User se matrix input lene ke liye helper function."""
  while True:
    try:
      rows = int(input(f"\nEnter number of rows for {name}: "))
      cols = int(input(f"Enter number of columns for {name}: "))
      if rows <= 0 or cols <= 0:
        print("Rows aur columns 0 se bade hone chahiye.")
        continue

      print(
          f"Enter elements row by row ({cols} numbers per row, space separated):"
      )
      elements = []
      for i in range(rows):
        row = list(map(float, input(f"Row {i + 1}: ").strip().split()))
        if len(row) != cols:
          raise ValueError(f"Har row mein exactly {cols} numbers hone chahiye.")
        elements.append(row)

      return np.array(elements)
    except ValueError as e:
      print(f"Invalid input: {e}. Dobara try karo.")


def print_matrix(title, mat):
  """Matrix ko clean structured format mein print karne ke liye."""
  print(f"\n--- {title} ---")
  print(np.round(mat, 2))
  print("-" * (len(title) + 8))


def main():
  print("=" * 40)
  print("     MATRIX OPERATIONS TOOL (NumPy)")
  print("=" * 40)

  while True:
    print("\nChoose an operation:")
    print("1. Addition (A + B)")
    print("2. Subtraction (A - B)")
    print("3. Multiplication (A × B)")
    print("4. Transpose (Aᵀ)")
    print("5. Determinant (det(A))")
    print("6. Exit")

    choice = input("\nEnter choice (1-6): ").strip()

    if choice == "6":
      print("Exiting... Badhiya kaam bhai!")
      break

    if choice in ["1", "2", "3"]:
      A = get_matrix("Matrix A")
      B = get_matrix("Matrix B")
      print_matrix("Matrix A", A)
      print_matrix("Matrix B", B)

      if choice == "1":
        if A.shape != B.shape:
          print("Error: Addition ke liye dono matrices ka size same hona chahiye!")
        else:
          print_matrix("Result (A + B)", A + B)

      elif choice == "2":
        if A.shape != B.shape:
          print("Error: Subtraction ke liye dono matrices ka size same hona chahiye!")
        else:
          print_matrix("Result (A - B)", A - B)

      elif choice == "3":
        if A.shape[1] != B.shape[0]:
          print("Error: Multiplication ke liye A ke columns aur B ke rows equal hone chahiye!")
        else:
          print_matrix("Result (A × B)", np.matmul(A, B))

    elif choice == "4":
      A = get_matrix("Matrix A")
      print_matrix("Original Matrix A", A)
      print_matrix("Transpose (Aᵀ)", A.T)

    elif choice == "5":
      A = get_matrix("Matrix A")
      print_matrix("Matrix A", A)
      if A.shape[0] != A.shape[1]:
        print("Error: Determinant sirf square matrix (rows == cols) ka nikalta hai!")
      else:
        det = np.linalg.det(A)
        print(f"\nDeterminant of A: {round(det, 2)}")

    else:
      print("Invalid choice! 1 se 6 ke beech number dalo.")


if __name__ == "__main__":
  main()