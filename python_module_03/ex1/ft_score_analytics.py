import sys

def main():
	argv = sys.argv
	argc = len(argv)
	scores = []
	print("=== Player Score Analytics ===")
	if (argc == 1):
		print("No scores provided. Usage: "
		"python3 ft_score_analytics.py <score1> <score2> ...")
		return
	for arg in argv[1:]:
		try:
			score = int(arg)
			scores.append(score)
		except ValueError:
			print(f"score is not int {arg}")
	if len(scores) == 0:
		print("No valid scores to process.")
		return
	print(f"Scores processed: {scores}")
	print(f"Total players: {len(scores)}")
	print(f"Total score: {sum(scores)}")
	print(f"Average score: {sum(scores) / len(scores)}")
	print(f"High score: {max(scores)}")
	print(f"Low score: {min(scores)}")
	print(f"Score range: {max(scores) - min(scores)}\n")

if __name__ == "__main__":
	main()
