class MultipleFunctions:

    def Elegible():
        gender = input("Your Gender: ")
        age = int(input("Your Age: "))

        if gender == "male" and age >= 21:
            print("ELIGIBLE")
            message = "ELIGIBLE"
        elif gender == "female" and age >= 18:
            print("ELIGIBLE")
            message = "ELIGIBLE"
        else:
            print("NOT ELIGIBLE")
            message = "NOT ELIGIBLE"

        return message


    def SubFields():
        print("Sub-fields in AI are:")
        subFields = [
            "Machine Learning",
            "Neural Networks",
            "Vision",
            "Robotics",
            "Speech Processing",
            "Natural Language Processing"
        ]
        for fields in subFields:
            print(fields)


    def OddEven():
        Num = int(input("Enter a number: "))
        if Num % 2 == 0:
            print(Num, "is Even number")
            message = "Even number"
        else:
            print(Num, "is Odd number")
            message = "Odd number"
        return message


    def percentage():
        Subject1 = int(input("Subject 1: "))
        Subject2 = int(input("Subject 2: "))
        Subject3 = int(input("Subject 3: "))
        Subject4 = int(input("Subject 4: "))
        Subject5 = int(input("Subject 5: "))

        total = Subject1 + Subject2 + Subject3 + Subject4 + Subject5
        print("Total =", total)

        percentage = (total / 500) * 100
        print("Percentage =", percentage)


    def triangle():
        # Given values
        Height = 32
        Breadth = 34

        # Area of Triangle
        area = (Height * Breadth) / 2
        print("Height:", Height)
        print("Breadth:", Breadth)
        print("Area formula: (Height*Breadth)/2")
        print("Area of Triangle:", area)

        # Perimeter values
        Height1 = 2
        Height2 = 4
        Breadth2 = 4

        # Perimeter of Triangle
        perimeter = Height1 + Height2 + Breadth2
        print("Height1:", Height1)
        print("Height2:", Height2)
        print("Breadth:", Breadth2)
        print("Perimeter formula: Height1+Height2+Breadth")
        print("Perimeter of Triangle:", perimeter)
