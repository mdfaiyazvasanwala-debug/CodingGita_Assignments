// // Question-1: Guess the Output

//     const greet = (name = "Guest") => {
//         console.log("Hello " + name);
//     };

//     greet();
//     greet("Arjun");

//     // Output:
//     // Hello Guest
//     // Hello Arjun


// // ============================================================

// // Question-2: Debug the Code

//     // CORRECTED CODE:
//     const greet = (name = "Guest") => {
//         console.log("Hello " + name);
//     };

//     greet();

//     // Output:
//     // Hello Guest


// // ============================================================

// // Question-3: Default Parameters

//     // Example:
//     const show = (value = "default") => console.log(value);
//     show();            // default
//     show(undefined);   // default
//     show(null);        // null
//     show(0);           // 0

//     // Output:
//     // default
//     // default
//     // null
//     // 0


// // ============================================================

// // Question-4: welcome with Default Name

//     const welcome = (name = "Student") => {
//         console.log(`Welcome, ${name}!`);
//     };

//     welcome();
//     welcome("Rahul");

//     // Output:
//     // Welcome, Student!
//     // Welcome, Rahul!


// // ============================================================

// // Question-5: Sum with Default Parameter

//     const addNumbers = (a, b = 10) => a + b;

//     console.log(addNumbers(5));
//     console.log(addNumbers(5, 20));

//     // Output:
//     // 15
//     // 25

