// ===== Section 7: Shallow Copy vs Deep Copy =====

// ---------- Theory Question ----------
// Q7. A shallow copy copies only the top-level properties; nested objects/arrays are still shared
// by reference with the original. A deep copy duplicates everything, including nested levels,
// so the copy is completely independent.
// Prefer a deep copy when the data has nested objects/arrays and you will change the copy
// without touching the original (e.g. updating state, editing a draft, caching data).
// Note: JSON.parse(JSON.stringify()) loses functions, undefined and Dates; structuredClone() is
// a better built-in deep copy.
