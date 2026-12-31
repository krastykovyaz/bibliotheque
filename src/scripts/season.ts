// From 20 December to 14 January an unwritten greeting is a New Year one.
export const newYear = (d = new Date()) => (d.getMonth() === 11 && d.getDate() >= 20) || (d.getMonth() === 0 && d.getDate() <= 14);
