// ===== Section 5: Copying Objects & Arrays =====

// ---------- Theory Question ----------
// Q7. `copy = original` only copies the reference, so both names point to the SAME object and
// a change through one shows up in the other.
// Object.assign({}, original) and { ...original } create a NEW object and copy the properties
// into it, so top-level changes in the copy do not affect the original (this is a shallow copy;
// nested objects are still shared).
