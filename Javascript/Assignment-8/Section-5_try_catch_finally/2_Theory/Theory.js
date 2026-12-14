// Question: 
// return inside try:
//   The finally block still runs before the function returns the value.
//
// error re-thrown in catch:
//   If catch does  throw error;  the finally block still runs first, and only then does the
//   error move on to the outer code. So finally runs in every case - success, handled
//   error, or re-thrown error.
