// ทำนายผลก่อน แล้วเปลี่ยน input หนึ่งค่าและรันซ้ำ
const rows = [
  { customer: "A", amount: "10" },
  { customer: "A", amount: 5 },
  { customer: "B", amount: "7" },
];
const totals = new Map();                 // เก็บยอดสะสมหนึ่งค่าต่อ customer
for (const row of rows) {                 // อ่าน record ตามลำดับ input
  const amount = Number(row.amount);      // แปลงข้อความเป็นตัวเลข
  totals.set(row.customer, (totals.get(row.customer) ?? 0) + amount);
}
console.log([...totals].sort(([a], [b]) => a.localeCompare(b)));
// [['A', 15], ['B', 7]] คือยอดที่คาดหวัง
