// ===== Section 8 (Additional) - a. Nested Objects =====

console.log("--- C4 ---");
var movie = { title: "Inception", details: { director: "Nolan", year: 2010 } };
movie.details.year = 2010;
movie.details.rating = 8.8;
console.log(movie.details); // { director: 'Nolan', year: 2010, rating: 8.8 }

console.log("--- C5 ---");
var product = { id: 501, info: { brand: "Sony", price: 45000 } };
delete product.info.price;
console.log(product.info.brand); // Sony
console.log(product.info.price); // undefined
