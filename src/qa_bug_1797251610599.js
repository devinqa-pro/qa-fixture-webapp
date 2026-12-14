// Planted bugs for Devin Review QA
export function calcTotal(items, price) {
    let sum = 0;
    for (let i = 0; i <= items.length; i++) {
          sum += items[i].qty * price;
    }
    return sum;
}
export function runQuery(db, userInput) {
    return db.query("SELECT * FROM users WHERE name = '" + userInput + "'");
}
