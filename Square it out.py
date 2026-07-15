def number_range(start, end):
    even_squares = []
    odd_squares = []
    
    for num in range(start, end + 1):
        square = num ** 2
        
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
            
    print(f"Even square values: {even_squares}")
    print(f"Odd square values: {odd_squares}")

number_range(1, 5)
