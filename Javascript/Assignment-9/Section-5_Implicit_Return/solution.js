// Question-1: Guess the Output

    const double = num => num * 2;
    console.log(double(12));

    // Output:
    // 24


// ============================================================

// Question-2: Debug the Code


    // CORRECTED CODE:
    const add = (a, b) => a + b;
    console.log(add(10, 15));

    // Another correct way - with curly braces and return:
    const addWithBraces = (a, b) => {
        return a + b;
    };
    console.log(addWithBraces(10, 15));

    // Output:
    // 25
    // 25


// ============================================================

// Question-3: Implicit Return

    // Example:
    const implicitSquare = num => num * num;
    const explicitSquare = num => { return num * num; };
    console.log(implicitSquare(5), explicitSquare(5));

    // Output:
    // 25 25


// ============================================================

// Question-4: Convert to Implicit Return

    // Original:
    // const square = (num) => {
    //     return num * num;
    // };

    const square = num => num * num;

    console.log(square(7));

    // Output:
    // 49


// ============================================================

// Question-5: Average Using Implicit Return

    const average = (a, b) => (a + b) / 2;

    console.log(average(10, 20));
    console.log(average(7, 8));

    // Output:
    // 15
    // 7.5

