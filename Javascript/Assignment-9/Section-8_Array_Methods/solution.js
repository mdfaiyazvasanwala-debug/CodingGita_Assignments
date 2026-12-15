// // ############################################################
// // A. forEach()
// // ############################################################

// // Question-1: Guess the Output
//     const numbers = [10, 20, 30, 40];

//     numbers.forEach(num => {
//         console.log(num);
//     });

//     // Output:
//     // 10
//     // 20
//     // 30
//     // 40

// // ============================================================

// // Question-2: Debug the Code
//     // BROKEN CODE:
//     // const numbers = [5, 10, 15];
//     //
//     // numbers.forEach(num {
//     //     console.log(num * 2);
//     // });
//     //
//     // WHEN RUN -> Error: SyntaxError: missing ) after argument list
//     //
//     // WHY: The arrow => is missing after the parameter num.

//     // CORRECTED CODE:
//     const numbers = [5, 10, 15];

//     numbers.forEach(num => {
//         console.log(num * 2);
//     });

//     // Output:
//     // 10
//     // 20
//     // 30

// // ============================================================

// // Question-3: Purpose of forEach
//     // What is the purpose of the forEach() method? Does it return a new array?
//     //
//     // forEach() runs a given function once for every element of an array, in order. It is used to DO something with each element - print it, add it to a total, update something outside.
//     //
//     // It does NOT return a new array. It always returns undefined, so use map() when you need a new array.

//     // Example:
//     const result = [1, 2, 3].forEach(n => n * 2);
//     console.log(result);

//     // Output:
//     // undefined

// // ============================================================

// // Question-4: Print Each Fruit

//     const fruits = ["Apple", "Banana", "Mango"];

//     fruits.forEach(fruit => {
//         console.log(fruit);
//     });

//     // Output:
//     // Apple
//     // Banana
//     // Mango


// // ============================================================

// // Question-5: Print the Square of Each Number

//     const numbers = [2, 4, 6, 8];

//     numbers.forEach(num => {
//         console.log(num * num);
//     });

//     // Output:
//     // 4
//     // 16
//     // 36
//     // 64


// // ============================================================

// // Question-6: Print Student Name with Marks

//     const students = [
//         { name: "Jenil", marks: 85 },
//         { name: "Krishna", marks: 92 },
//         { name: "Arjun", marks: 78 },
//         { name: "Rahul", marks: 95 }
//     ];

//     students.forEach(student => {
//         console.log(`${student.name} scored ${student.marks} marks`);
//     });

//     // Output:
//     // Jenil scored 85 marks
//     // Krishna scored 92 marks
//     // Arjun scored 78 marks
//     // Rahul scored 95 marks


// // ============================================================

// // Question-7: Total Price of Each Cart Product

//     const cart = {
//         id: 101,
//         items: [
//             { product: "Laptop", price: 45000, quantity: 1 },
//             { product: "Mouse", price: 800, quantity: 2 },
//             { product: "Keyboard", price: 1500, quantity: 1 }
//         ]
//     };

//     cart.items.forEach(item => {
//         console.log(`${item.product}: ${item.price * item.quantity}`);
//     });

//     // Output:
//     // Laptop: 45000
//     // Mouse: 1600
//     // Keyboard: 1500



// // ############################################################
// // B. map()
// // ############################################################

// // Question-1: Guess the Output

//     const numbers = [1, 2, 3, 4];

//     const squares = numbers.map(num => num * num);

//     console.log(squares);

//     // Output:
//     // [ 1, 4, 9, 16 ]


// // ============================================================

// // Question-2: Debug the Code

//     // BROKEN CODE:
//     // const numbers = [10, 20, 30];
//     //
//     // const result = numbers.map(num => {
//     //     num + 5;
//     // });
//     //
//     // console.log(result);
//     //
//     // WHEN RUN -> Output:
//     // [ undefined, undefined, undefined ]
//     //
//     // WHY: The arrow function uses curly braces but has no return, so every call returns undefined and map() builds an array of undefined values.

//     // CORRECTED CODE:
//     const numbers = [10, 20, 30];

//     const result = numbers.map(num => {
//         return num + 5;
//     });

//     console.log(result);

//     // Or with implicit return:
//     console.log(numbers.map(num => num + 5));

//     // Output:
//     // [ 15, 25, 35 ]
//     // [ 15, 25, 35 ]


// // ============================================================

// // Question-3: map vs forEach

//     // What is the difference between map() and forEach()?
//     //
//     //  map()     - returns a NEW array made from the values returned by the callback for each element. Use it to transform data. It can be chained (map().filter()).
//     //  forEach() - returns undefined. It just runs the callback for each element, used for side effects such as printing or updating a variable. It cannot be chained.
//     //
//     // Neither changes the original array (unless you change it inside the callback).

//     // Example:
//     const nums = [1, 2, 3];
//     console.log(nums.map(n => n * 2));
//     console.log(nums.forEach(n => n * 2));

//     // Output:
//     // [ 2, 4, 6 ]
//     // undefined


// // ============================================================

// // Question-4: Increase Each Number by 10

//     const numbers = [5, 10, 15, 20];

//     const increased = numbers.map(num => num + 10);

//     console.log(increased);

//     // Output:
//     // [ 15, 20, 25, 30 ]


// // ============================================================

// // Question-5: Names to Uppercase

//     const names = ["rahul", "krishna", "arjun"];

//     const upperNames = names.map(name => name.toUpperCase());

//     console.log(upperNames);

//     // Output:
//     // [ 'RAHUL', 'KRISHNA', 'ARJUN' ]


// // ============================================================

// // Question-6: Movie Titles in Uppercase

//     const movies = [
//         { title: "Inception", rating: 8.8 },
//         { title: "Interstellar", rating: 8.6 },
//         { title: "The Dark Knight", rating: 9.0 },
//         { title: "Tenet", rating: 7.5 }
//     ];

//     const titles = movies.map(movie => movie.title.toUpperCase());

//     console.log(titles);

//     // Output:
//     // [ 'INCEPTION', 'INTERSTELLAR', 'THE DARK KNIGHT', 'TENET' ]


// // ============================================================

// // Question-7: Add 5 Bonus Marks

//     const students = [
//         { name: "Jenil", marks: 85 },
//         { name: "Krishna", marks: 92 },
//         { name: "Arjun", marks: 78 },
//         { name: "Rahul", marks: 95 }
//     ];

//     const updatedStudents = students.map(student => ({
//         name: student.name,
//         updatedMarks: student.marks + 5
//     }));

//     console.log(updatedStudents);

//     // Output:
//     // [
//     //   { name: 'Jenil', updatedMarks: 90 },
//     //   { name: 'Krishna', updatedMarks: 97 },
//     //   { name: 'Arjun', updatedMarks: 83 },
//     //   { name: 'Rahul', updatedMarks: 100 }
//     // ]



// // ############################################################
// // C. filter()
// // ############################################################

// // Question-1: Guess the Output

//     const numbers = [10, 15, 20, 25, 30];

//     const result = numbers.filter(num => num >= 20);

//     console.log(result);

//     // Output:
//     // [ 20, 25, 30 ]


// // ============================================================

// // Question-2: Debug the Code

//    // BROKEN CODE:
//     // const numbers = [5, 12, 18, 7, 25];
//     //
//     // const result = numbers.filter(num => {
//     //     num > 10;
//     // });
//     //
//     // console.log(result);
//     //
//     // WHEN RUN -> Output:
//     // []
//     //
//     // WHY: Inside curly braces nothing is returned, so the callback always gives undefined (treated as false) and filter() keeps no elements.

//     // CORRECTED CODE:
//     const numbers = [5, 12, 18, 7, 25];

//     const result = numbers.filter(num => {
//         return num > 10;
//     });

//     console.log(result);

//     // Or with implicit return:
//     console.log(numbers.filter(num => num > 10));

//     // Output:
//     // [ 12, 18, 25 ]
//     // [ 12, 18, 25 ]


// // ============================================================

// // Question-3: Purpose of filter

//     // What is the purpose of the filter() method? What does it return?
//     //
//     // filter() checks every element with a test function (callback that returns true or false) and keeps only the elements for which the test returns true.
//     //
//     // It returns a NEW array containing only the matching elements (an empty array [] if nothing matches). The original array is not changed.

//     // Example:
//     const numbers = [1, 2, 3, 4, 5, 6];
//     console.log(numbers.filter(n => n % 2 === 0));
//     console.log(numbers.filter(n => n > 10));

//     // Output:
//     // [ 2, 4, 6 ]
//     // []


// // ============================================================

// // Question-4: Even Numbers

//     const numbers = [11, 14, 17, 20, 23, 26];

//     const evenNumbers = numbers.filter(num => num % 2 === 0);

//     console.log(evenNumbers);

//     // Output:
//     // [ 14, 20, 26 ]


// // ============================================================

// // Question-5: Marks Greater Than 80

//     const marks = [75, 88, 92, 60, 85, 70];

//     const topMarks = marks.filter(mark => mark > 80);

//     console.log(topMarks);

//     // Output:
//     // [ 88, 92, 85 ]


// // ============================================================

// // Question-6: Movies with Rating 8.5 or Higher

//     const movies = [
//         { title: "Inception", rating: 8.8 },
//         { title: "Interstellar", rating: 8.6 },
//         { title: "The Dark Knight", rating: 9.0 },
//         { title: "Tenet", rating: 7.5 }
//     ];

//     const topMovies = movies.filter(movie => movie.rating >= 8.5);

//     console.log(topMovies);

//     // Output:
//     // [
//     //   { title: 'Inception', rating: 8.8 },
//     //   { title: 'Interstellar', rating: 8.6 },
//     //   { title: 'The Dark Knight', rating: 9 }
//     // ]


// // ============================================================

// // Question-7: Cart Products with Total Price Above 2000

//     const cart = {
//         id: 101,
//         items: [
//             { product: "Laptop", price: 45000, quantity: 1 },
//             { product: "Mouse", price: 800, quantity: 2 },
//             { product: "Keyboard", price: 1500, quantity: 1 },
//             { product: "Headphones", price: 2500, quantity: 1 }
//         ]
//     };

//     const expensiveItems = cart.items.filter(item => item.price * item.quantity > 2000);

//     console.log(expensiveItems);

//     // Output:
//     // [
//     //   { product: 'Laptop', price: 45000, quantity: 1 },
//     //   { product: 'Headphones', price: 2500, quantity: 1 }
//     // ]



// // ############################################################
// // D. reduce()
// // ############################################################

// // Question-1: Guess the Output

//     const fruits = ["Apple", "Banana", "Mango", "Apple", "Orange"];

//     const result = fruits.reduce((acc, fruit) => {
//         return acc + fruit + " ";
//     }, "");

//     console.log(result);

//     // Output:
//     // Apple Banana Mango Apple Orange


// // ============================================================

// // Question-2: Debug the Code

//     // BROKEN CODE:
//     // const numbers = [5, 10, 15, 20];
//     //
//     // const total = numbers.reduce((sum, num) => {
//     //     sum + num;
//     // }, 0);
//     //
//     // console.log(total);
//     //
//     // WHEN RUN -> Output:
//     // undefined
//     //
//     // WHY: The callback has curly braces but no return, so the accumulator becomes undefined after the first step and reduce() ends with undefined. The callback must return the new accumulator value.

//     // CORRECTED CODE:
//     const numbers = [5, 10, 15, 20];

//     const total = numbers.reduce((sum, num) => {
//         return sum + num;
//     }, 0);

//     console.log(total);

//     // Output:
//     // 50


// // ============================================================

// // Question-3: Purpose of reduce

//     // What is the purpose of the reduce() method? What does it return?
//     //
//     // reduce() goes through an array and combines all its elements into ONE single value, carrying an accumulator along. For each element the callback receives (accumulator, currentElement) and must return the new accumulator. The second argument of reduce() is the starting value of the accumulator.
//     //
//     // It returns that single final value - which can be a number (sum, product), a string, an object (grouping, counting) or even an array.

//     // Example:
//     console.log([1, 2, 3, 4].reduce((sum, n) => sum + n, 0));

//     // Output:
//     // 10


// // ============================================================

// // Question-4: Count the Frequency of Each Character

//     const str = "CodingGita";

//     const frequency = str.split("").reduce((acc, char) => {
//         acc[char] = (acc[char] || 0) + 1;
//         return acc;
//     }, {});

//     Object.entries(frequency).forEach(([char, count]) => {
//         console.log(char + " : " + count);
//     });

//     // Output:
//     // C : 1
//     // o : 1
//     // d : 1
//     // i : 2
//     // n : 1
//     // g : 1
//     // G : 1
//     // t : 1
//     // a : 1


// // ============================================================

// // Question-5: Product of All Numbers

//     const numbers = [2, 3, 4, 5];

//     const product = numbers.reduce((acc, num) => acc * num, 1);

//     console.log(product);

//     // Output:
//     // 120


// // ============================================================

// // Question-6: Total Cart Amount

//     const cart = {
//         id: 101,
//         items: [
//             { product: "Laptop", price: 45000, quantity: 1 },
//             { product: "Mouse", price: 800, quantity: 2 },
//             { product: "Keyboard", price: 1500, quantity: 1 },
//             { product: "Headphones", price: 2500, quantity: 1 }
//         ]
//     };

//     const totalAmount = cart.items.reduce((total, item) => {
//         return total + item.price * item.quantity;
//     }, 0);

//     console.log("Total cart amount:", totalAmount);

//     // Output:
//     // Total cart amount: 50600


// // ============================================================

// // Question-7: Group Movies by Release Year

//     const data = {
//         movies: [
//             { name: "Dangal", rating: 8.3, yearOfRelease: 2016 },
//             { name: "Inception", rating: 8.8, yearOfRelease: 2010 },
//             { name: "3 Idiots", rating: 8.4, yearOfRelease: 2009 },
//             { name: "Interstellar", rating: 8.7, yearOfRelease: 2014 },
//             { name: "Avatar", rating: 7.9, yearOfRelease: 2009 }
//         ]
//     };

//     const grouped = data.movies.reduce((acc, movie) => {
//         if (!acc[movie.yearOfRelease]) {
//             acc[movie.yearOfRelease] = [];
//         }
//         acc[movie.yearOfRelease].push(movie.name);
//         return acc;
//     }, {});

//     Object.entries(grouped).forEach(([year, names]) => {
//         console.log(year + " : " + names.join(", "));
//     });

//     // Output:
//     // 2009 : 3 Idiots, Avatar
//     // 2010 : Inception
//     // 2014 : Interstellar
//     // 2016 : Dangal

