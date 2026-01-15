import csv
import sys


def main():

    # TODO: Check for command-line usage
    if len(sys.argv) != 3:
        print("Missing files' names")

    # TODO: Read database file into a variable
    rows = []
    with open(sys.argv[1]) as file:
        data = csv.DictReader(file)
        strs = data.fieldnames
        for row in data:
            rows.append(row)

    # TODO: Read DNA sequence file into a variable
    with open(sys.argv[2]) as file:
        sequence = file.read()

    # TODO: Find longest match of each STR in DNA sequence
    STRs = []
    j = len(strs)
    for i in range(1,j):
        a = longest_match(sequence, strs[i])
        STRs.append(a)



    # TODO: Check database for matching profiles
    array= []
    for row in rows:
        arrays = 0
        for i in range(1, j):
            if int(row[strs[i]]) == STRs[i -1]:
                array.append(True)
            else:
                array.append(False)

        for i in range(j-1):
            if array[i] == True:
                arrays += 1
        if arrays == j - 1:
            print(row["name"])
            break
        else:
            array.clear()


    else:
        print("No match")



    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
