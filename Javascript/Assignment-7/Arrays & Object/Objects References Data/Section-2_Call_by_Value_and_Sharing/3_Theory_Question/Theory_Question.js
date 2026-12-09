// ===== Section 2: Call by Value & Call by Reference (Call by Sharing) =====

// ---------- Theory Question ----------
// Q7. JavaScript always passes a COPY of the argument into the function (call by value).
// For primitives the copy is the value itself. For objects the value being copied is the
// reference (address), so the parameter and the original variable point to the same object.
// This is called "Call by Sharing":
//  - changing properties through the parameter changes the original object
//  - reassigning the parameter (param = {...}) only changes the local copy of the reference
