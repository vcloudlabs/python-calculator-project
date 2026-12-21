def divide(dividend, divisor):
	"""Return the result of dividing dividend by divisor."""
	if divisor == 0:
		raise ZeroDivisionError("Cannot divide by zero")
	return dividend / divisor
