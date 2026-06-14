x = 10
lr = 0.1
#تابع x ^ 2
for step in range(20):
    gradient = 2 * x
    x = x - lr * gradient

    loss = x ** 2

    print(
        f"step={step:02d} "
        f"x={x:.4f} "
        f"loss={loss:.4f}"
    )