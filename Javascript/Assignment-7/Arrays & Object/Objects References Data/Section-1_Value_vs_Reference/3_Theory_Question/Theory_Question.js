// ===== Section 1: Reference Datatype & Value Datatype =====

// ---------- Theory Question ----------
// Q7. Value vs Reference datatype
// Value datatypes (number, string, boolean, null, undefined, symbol, bigint) store the actual
// value in the variable. Assigning copies the value, so the two variables are independent.
//   Example: let x = 10; let y = x; y = 20;  // x is still 10
// Reference datatypes (object, array, function) store a reference (address) to the data in
// memory. Assigning copies the reference, so both variables point to the same data.
//   Example: let p = {n: 1}; let q = p; q.n = 2;  // p.n is also 2
