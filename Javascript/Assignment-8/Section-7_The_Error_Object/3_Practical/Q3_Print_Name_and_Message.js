// Question: 
try {
  let product = undefined;
  console.log(product.price);
} catch (error) {
  console.log("Error name   :", error.name);
  console.log("Error message:", error.message);
}
// Error name   : TypeError
// Error message: Cannot read properties of undefined (reading 'price')
