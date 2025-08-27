print ("INTERACTIVE TEXT ANALYZER")

while True:
    jc_sentence = input("\n Enter a sentence: ")

    while True:
        print("\nChoose an operation: ")
        print(" 0. Enter new sentence " \
        "\n 1. Reverse the sentence " \
        "\n 2. Count vowels " \
        "\n 3. Check if palindrome" \
        "\n 4. Find and replace a word" \
        "\n 5. Format (title case)" \
        "\n 6. Split into words" \
        "\n 7. Word frequency counter" \
        "\n 8. Swap case" \
        "\n 9. Exit")

        jc_choice = input("Choose: ")

        if jc_choice == "0":
            break  

        elif jc_choice == "1":
            print("Reversed:", jc_sentence[::-1])

        elif jc_choice == "2":
            jc_vowels = "aAeEiIoOuU"
            jc_count = 0
            for jc_ch in jc_sentence:
                if jc_ch in jc_vowels:
                    jc_count += 1
            print("Vowel count:", jc_count)

        elif jc_choice == "3":
            jc_cleaned = "".join(jc_ch.lower() for jc_ch in jc_sentence if jc_ch.isalnum())
            if jc_cleaned == jc_cleaned[::-1]:
                print("It is a palindrome.")
            else:
                print("It is not a palindrome.")

        elif jc_choice == "4":
            jc_old = input("Enter word/s to find: ")
            jc_new = input("Enter word/s to replace it with: ")
            jc_sentence = jc_sentence.replace(jc_old, jc_new)
            print("Updated sentence:", jc_sentence)

        elif jc_choice == "5":
            print("Title Case:", jc_sentence.title())

        elif jc_choice == "6":
            print("Word count:", jc_sentence.split())

        elif jc_choice == "7":
            jc_words = jc_sentence.lower().split()
            jc_freq = {}
            for jc_curword in jc_words:
                if jc_curword in jc_freq:
                    jc_freq[jc_curword] += 1
                else:
                    jc_freq[jc_curword] = 1
            print("Word Frequency:", jc_freq)

        elif jc_choice == "8":
            print("Swapped Case:", jc_sentence.swapcase())

        elif jc_choice == "9":
            print("Exiting program. Hope you had fun!")
            exit()

        else:
            print("Invalid. Choose other option.")
