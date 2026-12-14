// Question: 
let city = null;

try {
  console.log(city.toUpperCase());
} catch (error) {
  console.log(error.message);   // Cannot read properties of null (reading 'toUpperCase')
}
console.log("Program continues");
