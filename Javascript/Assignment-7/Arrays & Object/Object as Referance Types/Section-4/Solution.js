// Question-1
var arr1 = [10, 20, 30];
var arr2 = arr1;

arr2.push(40);
arr1[0] = 100;

console.log(arr1); // [100, 20, 30, 40]
console.log(arr2); // [100, 20, 30, 40]

// Question-2
// Arrays are reference types.
// Assigning an array copies its reference, not its elements.
// Both variables point to the same array.

// Question-3
var numbers = [5, 10, 15];

var numbers2 = numbers;

numbers2[0] = 100;
numbers2.push(20);

console.log(numbers);

// Question-4
var list1 = [1, 2, 3];
var list2 = list1;

list1[0] = 50;
list2.push(4);

console.log(list1);

// Both variables point to the same array.