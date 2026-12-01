// Tokyo Street Food Master Catalog
const STALLS_DATA = [
  {
    id: 1,
    num: "#01",
    name: "OG SMOKE YAKITORI",
    japanese: "元祖 煙 焼き鳥",
    district: "Chome-1 Omoide Alley, Stall #4 • Binchotan Charcoal",
    area: "Omoide Yokocho",
    coords: [35.6934, 139.6998], // Shinjuku Memory Lane
    status: "OPEN NOW",
    hours: "UNTIL 4:30 AM",
    isLateNight: true,
    distance: "120M",
    distanceMeters: 120,
    priceTier: "$",
    rating: 4.9,
    reviewCount: "1.4K",
    mustOrder: "Tare Glazed Skewers",
    mustOrderPrice: "¥450 ($3.50)",
    curatorTip: 'Ask for "kawa wa shio, tsukune wa tare". Strict cash only. Corner stool #1 catches the best embers.',
    image: "https://lh3.googleusercontent.com/aida-public/AB6AXuA33kCu7UsDGZaJdW9RhK_pR88nju_6n1U6qPytGiUsTeuU8Td-hG1uL___ydaGM3yF2vkI1c_fnSZUYbDt7dUyT58quwgqR30Yqsh1IHwSUUIu8v__88w7lM6weR7vlmYdmKGqjAhixCrtCoJbT3jFgjoAnTlnpCJNh8m5vePHODycMXbg6KbSRRJ1WUKgkhyptrSO5ogCfyTBcd-hA0lr6vg7um-mw1JPdo-46rh4",
    since: "SINCE 1978 • SMOKY ALLEY LEGEND",
    description: "The beating heart of memory lane. Billowing white smoke, glowing binchotan coals, and 45 years of unbroken glaze legacy passed through three generations.",
    menu: [
      { name: "Negima (Thigh & Leek)", price: "¥420", desc: "Sweet leek caramelized with juicy chicken thigh" },
      { name: "Tsukune with Raw Yolk", price: "¥520", desc: "Hand-pounded minced chicken skewer in 40-year aged tare" },
      { name: "Kawa (Crispy Skin)", price: "¥380", desc: "Quadruple-skewered and blistered over maximum charcoal heat" },
      { name: "Shiitake with Ponzu", price: "¥400", desc: "Thick mountain cap grilled with butter and coarse sea salt" }
    ]
  },
  {
    id: 2,
    num: "#02",
    name: "GOLDEN FLAME GYOZA",
    japanese: "黄金炎 餃子",
    district: "Center Gai Underground Gate B • Pan Fried Winged Dumplings",
    area: "Shibuya Center-Gai",
    coords: [35.6601, 139.6982],
    status: "OPEN NOW",
    hours: "UNTIL 3:00 AM",
    isLateNight: true,
    distance: "240M",
    distanceMeters: 240,
    priceTier: "$",
    rating: 4.8,
    reviewCount: "890",
    mustOrder: "Crispy Hanetsuki Gyoza",
    mustOrderPrice: "¥600 ($4.00)",
    curatorTip: "Secret dipping sauce ratio: 80% vinegar, 20% soy sauce with a spoonful of black sesame ra-yu.",
    image: "https://images.unsplash.com/photo-1541696432-82c6da8ce7bf?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 1986 • SHIBUYA DUMPLING VAULT",
    description: "Fierce cast iron flame creating an impossibly thin, crispy lattice skirt around pork and garlic chive dumplings.",
    menu: [
      { name: "Crispy Winged Gyoza (6pcs)", price: "¥600", desc: "Signature paper-thin lace crust with Berkshire pork" },
      { name: "Spicy Garlic Chive Gyoza", price: "¥650", desc: "Folded with fresh Chinese leeks and fermented chili oil" },
      { name: "Steamed Sui-Gyoza in Dashi", price: "¥580", desc: "Silky dumpling skins swimming in warm bonito-kelp broth" }
    ]
  },
  {
    id: 3,
    num: "#03",
    name: "MIDNIGHT TAIYAKI LAB",
    japanese: "深夜鯛焼き 研究所",
    district: "Sanko Alleyway Corner • Historic Cast Iron Press",
    area: "Shinjuku Golden Gai",
    coords: [35.6942, 139.7045],
    status: "OPEN NOW",
    hours: "UNTIL 5:00 AM",
    isLateNight: true,
    distance: "380M",
    distanceMeters: 380,
    priceTier: "$",
    rating: 4.7,
    reviewCount: "740",
    mustOrder: "Black Sesame & Sweet Bean",
    mustOrderPrice: "¥380 ($2.50)",
    curatorTip: "Ask for 'Hane-tsuki' to keep the crispy overflow batter edges intact.",
    image: "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 1992 • RETRO PRESS WORKSHOP",
    description: "Single-serving heavy iron scissors molds creating fish-shaped pastries stuffed from head to tail with Hokkaido azuki beans.",
    menu: [
      { name: "Classic Azuki Bean Taiyaki", price: "¥350", desc: "Hand-mashed Tokachi sweet red beans, crisp edges" },
      { name: "Roasted Black Sesame Paste", price: "¥380", desc: "Earthy, velvety black sesame with touch of sea salt" },
      { name: "Matcha Custard & Mochi", price: "¥420", desc: "Kyoto Uji matcha custard with soft chewy mochi center" }
    ]
  },
  {
    id: 4,
    num: "#04",
    name: "DRAGON BREATH TSUKEMEN",
    japanese: "竜息 濃厚つけ麺",
    district: "Dogenzaka Sub-level 1 • Stand Up Noodle Counter",
    area: "Dogenzaka",
    coords: [35.6586, 139.6967],
    status: "OPEN NOW",
    hours: "UNTIL 6:00 AM",
    isLateNight: true,
    distance: "510M",
    distanceMeters: 510,
    priceTier: "$$",
    rating: 4.9,
    reviewCount: "2.1K",
    mustOrder: "Level 5 Kuro Mayu Dipping Noodle",
    mustOrderPrice: "¥1,200 ($8.00)",
    curatorTip: "Ask for 'soup-wari' (dashi top up) once you finish noodles to drink the remaining broth.",
    image: "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 2004 • SHIBUYA NOODLE UNDERGROUND",
    description: "Thick hand-cut noodles plunged into 18-hour simmered pork bone & dried bonito dipping gravy swirling with burnt garlic oil.",
    menu: [
      { name: "Special Kuro Mayu Tsukemen", price: "¥1,200", desc: "Roasted garlic oil, double chashu, seasoned soft-boiled egg" },
      { name: "Spicy Red Dragon Tsukemen", price: "¥1,250", desc: "Habanero and sansho peppercorn infused spicy dipping reduction" },
      { name: "Chashu Rice Bowl (Side)", price: "¥400", desc: "Torched pork belly burnt ends over steamed rice" }
    ]
  },
  {
    id: 5,
    num: "#05",
    name: "OCTO CRUSH TAKOYAKI",
    japanese: "蛸撃ち たこ焼き",
    district: "Meiji-Dori Crossing • Copper Griddle Stall",
    area: "Harajuku / Shibuya Border",
    coords: [35.6648, 139.7028],
    status: "OPEN NOW",
    hours: "UNTIL 2:00 AM",
    isLateNight: false,
    distance: "680M",
    distanceMeters: 680,
    priceTier: "$",
    rating: 4.6,
    reviewCount: "630",
    mustOrder: "Bonito Mountain Octopus Balls",
    mustOrderPrice: "¥750 ($5.00)",
    curatorTip: "Wait 2 minutes before your first bite—the molten dashi interior will scorch unprepared tongues.",
    image: "https://images.unsplash.com/photo-1596797038530-2c107229654b?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 1999 • FLAMING COPPER GRIDDLE",
    description: "Crispy exterior fried in beef tallow with whole baby octopus tentacles and dancing katsuobushi flakes.",
    menu: [
      { name: "Original Takoyaki (8pcs)", price: "¥750", desc: "Sweet brown sauce, Japanese kewpie, aonori, bonito flakes" },
      { name: "Green Onion & Ponzu Takoyaki", price: "¥850", desc: "Smothered with Kyoto scallions and citrus soy dip" },
      { name: "Cheese & Mentaiko Takoyaki", price: "¥900", desc: "Spicy cod roe mayo topped with torched cheddar" }
    ]
  },
  {
    id: 6,
    num: "#06",
    name: "CRACKLE BELLY BAO",
    japanese: "角煮 蒸しパン",
    district: "Shinjuku West Gate Alley 2 • Steamer Tower",
    area: "Nishi-Shinjuku",
    coords: [35.6912, 139.6961],
    status: "OPEN NOW",
    hours: "UNTIL 3:30 AM",
    isLateNight: true,
    distance: "820M",
    distanceMeters: 820,
    priceTier: "$",
    rating: 4.7,
    reviewCount: "580",
    mustOrder: "Braised Kakuni Pork Bao",
    mustOrderPrice: "¥680 ($4.50)",
    curatorTip: "Add the house pickled mustard greens for tart acidity against the rich pork fat.",
    image: "https://images.unsplash.com/photo-1563245372-f21724e3856d?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 2011 • STEAMED DOCK TRUCK",
    description: "Pillow-soft lotus leaf steamed buns wrapping 12-hour sake & soy braised pork belly that melts on contact.",
    menu: [
      { name: "Signature Kakuni Bao", price: "¥680", desc: "Thick braised pork belly, crushed peanuts, pickled mustard greens" },
      { name: "Crispy Panko Chicken Bao", price: "¥650", desc: "Golden fried chicken cutlet, spicy slaw, bulldog sauce" }
    ]
  },
  {
    id: 7,
    num: "#07",
    name: "IRON GRIDDLE KARE-PAN",
    japanese: "鉄板 カレーパン",
    district: "Koenji Market Archway #9 • Deep Fryer Pit",
    area: "Koenji",
    coords: [35.7053, 139.6496],
    status: "CLOSED • OPENS 17:00",
    hours: "OPENS 5:00 PM",
    isLateNight: false,
    distance: "2.1KM",
    distanceMeters: 2100,
    priceTier: "$",
    rating: 4.6,
    reviewCount: "510",
    mustOrder: "Panko Spiced Beef Curry Doughnut",
    mustOrderPrice: "¥420 ($2.80)",
    curatorTip: "Best eaten within 90 seconds of pulling from the fryer oil.",
    image: "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 1981 • COLD BEER & SPICE",
    description: "Crunchy golden panko sphere filled with slow-cooked dark beef curry and a soft runny quail egg.",
    menu: [
      { name: "Black Wagyu Curry Bread", price: "¥420", desc: "Flaky panko exterior, molten rich beef and onion curry" },
      { name: "Extra Spicy Red Habanero Curry", price: "¥450", desc: "Infused with ghost pepper and roasted spices" }
    ]
  },
  {
    id: 8,
    num: "#08",
    name: "LANTERN SMOKE KUSHI-KATSU",
    japanese: "赤提灯 串カツ",
    district: "Ebisu Yokocho Passage • Communal Counter",
    area: "Ebisu",
    coords: [35.6467, 139.7101],
    status: "OPEN NOW",
    hours: "UNTIL 4:00 AM",
    isLateNight: true,
    distance: "1.4KM",
    distanceMeters: 1400,
    priceTier: "$$",
    rating: 4.8,
    reviewCount: "1.1K",
    mustOrder: "Deep Fried Beef Skewer Set",
    mustOrderPrice: "¥980 ($6.50)",
    curatorTip: "Golden rule: strictly NO double dipping in the communal sauce metal vat.",
    image: "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 1995 • OSK TO TYO CELLAR",
    description: "Ultra-fine breadcrumbs fried in pure lard, dipped once into thin Worcestershire black sauce.",
    menu: [
      { name: "5-Piece Master Skewer Set", price: "¥980", desc: "Beef sirloin, quail egg, lotus root, asparagus, shrimp" },
      { name: "Giant Tiger Prawn Kushikatsu", price: "¥450", desc: "Jumbo wild prawn with house tartar dip" }
    ]
  },
  {
    id: 9,
    num: "#09",
    name: "SHIBUYA NEON ODD-RAMEN",
    japanese: "渋谷ネオン 泡系ラーメン",
    district: "Udagawacho Secret Basement • Vending Machine Ticket",
    area: "Shibuya",
    coords: [35.6619, 139.6975],
    status: "OPEN NOW",
    hours: "UNTIL 5:30 AM",
    isLateNight: true,
    distance: "310M",
    distanceMeters: 310,
    priceTier: "$$",
    rating: 4.9,
    reviewCount: "1.8K",
    mustOrder: "Aerated Foamy Chicken Paitan",
    mustOrderPrice: "¥1,100 ($7.50)",
    curatorTip: "Buy ticket at the vintage yellow vending machine before joining the underground queue.",
    image: "https://images.unsplash.com/photo-1557872943-16a5ac26437e?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 2018 • EXPERIMENTAL NOODLE CELL",
    description: "Espresso-style foamed chicken white broth emulsified with truffle oil and sous-vide duck breast slices.",
    menu: [
      { name: "Truffle Foam Paitan Ramen", price: "¥1,100", desc: "Frothy rich chicken soup, black truffle tapenade, rye noodles" },
      { name: "Smoked Duck Breast Chashu", price: "¥450", desc: "Slow cooked duck tenderloin with black pepper rim" }
    ]
  },
  {
    id: 10,
    num: "#10",
    name: "FROZEN MATCHA CRISP",
    japanese: "極冷 濃い抹茶モナカ",
    district: "Asakusa Alley B3 • Night Ice Window",
    area: "Asakusa",
    coords: [35.7147, 139.7967],
    status: "CLOSED • OPENS 11:00",
    hours: "OPENS 11:00 AM",
    isLateNight: false,
    distance: "5.4KM",
    distanceMeters: 5400,
    priceTier: "$",
    rating: 4.9,
    reviewCount: "3.2K",
    mustOrder: "Level 7 Ultra-Intense Matcha Monaka",
    mustOrderPrice: "¥550 ($3.80)",
    curatorTip: "Level 7 is the richest matcha ice cream commercially made on earth. Expect intense bitter umami.",
    image: "https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?auto=format&fit=crop&w=800&q=80",
    since: "SINCE 1861 • TEA MASTERS HEIRLOOM",
    description: "Ceremonial stone-ground green tea pressed between fragile, paper-thin toasted rice wafers.",
    menu: [
      { name: "Level 7 Extreme Matcha Wafer", price: "¥550", desc: "The deepest green tea gelato permissible by law" },
      { name: "Roasted Hojicha & Dark Chocolate", price: "¥500", desc: "Smoky roasted tea leaves churned with 70% cacao" }
    ]
  }
];

// Helper functions for bookmark persistence
function getSavedSpotIds() {
  try {
    const raw = localStorage.getItem('savedSpots');
    return raw ? JSON.parse(raw) : [1, 2, 4]; // Default presets matching Stitch screen
  } catch (e) {
    return [1, 2, 4];
  }
}

function isSpotSaved(id) {
  const ids = getSavedSpotIds();
  return ids.includes(Number(id));
}

function toggleSpotSave(id) {
  const numId = Number(id);
  let ids = getSavedSpotIds();
  if (ids.includes(numId)) {
    ids = ids.filter(i => i !== numId);
  } else {
    ids.push(numId);
  }
  localStorage.setItem('savedSpots', JSON.stringify(ids));
  return ids.includes(numId);
}

function getSavedStalls() {
  const ids = getSavedSpotIds();
  return STALLS_DATA.filter(s => ids.includes(s.id));
}

if (typeof module !== 'undefined') {
  module.exports = { STALLS_DATA, getSavedSpotIds, isSpotSaved, toggleSpotSave, getSavedStalls };
}
