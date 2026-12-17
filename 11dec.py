result=df[
    (df["Category"]=="Electronics") &
    (df["Price"]>50)
    ]
print(result)

 OrderID                      Product     Category  Quantity   Price
1       102          Mechanical Keyboard  Electronics         1   89.50
3       104              27-inch Monitor  Electronics         1  249.99
11      112  Noise-Cancelling Headphones  Electronics         1  149.99
12      113                 Webcam 1080p  Electronics         2   59.95
16      117             Portable SSD 1TB  Electronics         1  109.00
