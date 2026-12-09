// Question-1
let student1 = {
    name: "Rahul",
    scores: [80, 90, 85],

    getTotal: function() {
        let total = 0;

        for (let score of this.scores) {
            total += score;
        }

        return total;
    }
};

console.log("Total:", student1.getTotal());

// Question-2
let student2 = {
    name: "Priya",
    scores: [80, 90, 85, 75, 95],

    getAverage: function() {
        let total = 0;

        for (let score of this.scores) {
            total += score;
        }

        return total / this.scores.length;
    }
};

console.log("Average:", student2.getAverage());

// Question-3
let student3 = {
    name: "Amit",
    marks: [80, 90, 85],

    getResult: function() {
        let total = 0;

        for (let mark of this.marks) {
            total += mark;
        }

        return {
            total: total,
            average: total / this.marks.length
        };
    }
};

console.log(student3.getResult());

// Question-4
let student4 = {
    name: "Neha",
    scores: [80, 95, 85, 75],

    getHighest: function() {
        let highest = this.scores[0];

        for (let score of this.scores) {
            if (score > highest) {
                highest = score;
            }
        }

        return highest;
    }
};

console.log("Highest:", student4.getHighest());

// Question-5
let student5 = {
    name: "Karan",
    scores: [80, 90, 85],

    getAverage: function() {
        let total = 0;

        for (let score of this.scores) {
            total += score;
        }

        return total / this.scores.length;
    },

    getGrade: function() {
        let average = this.getAverage();

        if (average >= 80) {
            return "A";
        } else if (average >= 60) {
            return "B";
        } else {
            return "C";
        }
    }
};

console.log("Name:", student5.name);
console.log("Average:", student5.getAverage());
console.log("Grade:", student5.getGrade());