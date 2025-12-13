import sys

if len(sys.argv) != 2:
	print("Usage: python3 main.py <path_to_book>")
	sys.exit(1)

def get_book_text(filepath):
	with open(filepath) as f:
		file_contents = f.read()
	from stats import sorted_list
	sorted_list(file_contents)

def main():
	get_book_text(sys.argv[1])

main()
