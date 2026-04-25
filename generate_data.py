from __future__ import annotations

import argparse
import os
import random
import string
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal
from typing import Dict, List, Sequence, Set, Tuple

import psycopg2
from psycopg2 import OperationalError
from psycopg2.extras import Json


DEFAULT_COUNTS = {
    "city": 2250,
    "supplier": 2250,
    "product": 2250,
    "shippingcompany": 2250,
    "branch": 2250,
    "employee": 2250,
    "warehouse": 2250,
    "inventory": 2250,
    "suppliesbranch": 7500,
    "transportsfrom": 7500,
    "supplies": 2250,
}

SERIAL_START = 1
CITY_ZIP_START = 10000
MAX_UNIQUE_ATTEMPTS = 20_000

# US States for regions
REGIONS = [
    "Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware",
    "Florida", "Georgia", "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky",
    "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi",
    "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico",
    "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania",
    "Rhode Island", "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont",
    "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"
]

CATEGORIES = ["formal", "casual", "slippers", "sports"]
STATUSES = ["in_stock", "low", "out_of_stock"]

# Diverse first names
FIRST_NAMES = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Donald", "Sandra", "Mark", "Ashley",
    "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
    "Kenneth", "Dorothy", "Kevin", "Carol", "Brian", "Amanda", "George", "Melissa",
    "Edward", "Deborah", "Ronald", "Stephanie", "Timothy", "Rebecca", "Jason", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Angela", "Eric", "Shirley", "Jonathan", "Anna", "Stephen", "Brenda",
]

# Diverse last names
LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
    "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Young",
    "Allen", "King", "Wright", "Scott", "Torres", "Peterson", "Phillips", "Campbell",
    "Parker", "Evans", "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales",
    "Murphy", "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Peterson", "Cooper",
    "Peterson", "Brady", "Hall", "Rivera", "Hamilton", "Graham", "Sullivan", "Wallace",
    "Woods", "Cole", "West", "Jordan", "Owens", "Reynolds", "Fisher", "Ellis",
]

# US Cities with States
CITY_NAMES = [
    "New York, NY", "Los Angeles, CA", "Chicago, IL", "Houston, TX", "Phoenix, AZ",
    "Philadelphia, PA", "San Antonio, TX", "San Diego, CA", "Dallas, TX", "San Jose, CA",
    "Austin, TX", "Jacksonville, FL", "Fort Worth, TX", "Columbus, OH", "Charlotte, NC",
    "San Francisco, CA", "Indianapolis, IN", "Seattle, WA", "Denver, CO", "Washington, DC",
    "Boston, MA", "El Paso, TX", "Nashville, TN", "Detroit, MI", "Oklahoma City, OK",
    "Portland, OR", "Las Vegas, NV", "Memphis, TN", "Louisville, KY", "Baltimore, MD",
    "Milwaukee, WI", "Albuquerque, NM", "Tucson, AZ", "Fresno, CA", "Mesa, AZ",
    "Sacramento, CA", "Atlanta, GA", "Kansas City, MO", "Colorado Springs, CO", "Miami, FL",
    "Raleigh, NC", "Omaha, NE", "Long Beach, CA", "Virginia Beach, VA", "Oakland, CA",
    "Minneapolis, MN", "Tulsa, OK", "Tampa, FL", "Arlington, TX", "New Orleans, LA",
]

# Realistic product names for footwear
PRODUCT_NAMES_BASE = [
    ("red", "leather", "sneakers"), ("brown", "suede", "loafers"), ("black", "patent", "dress shoes"),
    ("white", "canvas", "slip-ons"), ("navy", "mesh", "athletic shoes"), ("tan", "nubuck", "boots"),
    ("grey", "knit", "casual shoes"), ("burgundy", "leather", "oxfords"), ("cream", "fabric", "slippers"),
    ("charcoal", "suede", "chukkas"), ("camel", "wool", "moccasins"), ("forest", "waterproof", "hiking boots"),
    ("olive", "cordura", "sneakers"), ("gold", "metallic", "flats"), ("silver", "sequined", "flats"),
    ("purple", "velvet", "flats"), ("teal", "turquoise", "sandals"), ("coral", "leather", "sandals"),
    ("peach", "fabric", "slippers"), ("mint", "canvas", "sneakers"), ("pink", "satin", "ballet flats"),
    ("rose", "leather", "ankle boots"), ("coffee", "suede", "desert boots"), ("chocolate", "leather", "loafers"),
    ("beige", "khaki", "boat shoes"), ("ivory", "linen", "sneakers"), ("black", "rubber", "rain boots"),
    ("red", "rubber", "rain boots"), ("yellow", "canvas", "slip-ons"), ("white", "rubber", "tennis shoes"),
    ("green", "mesh", "running shoes"), ("blue", "neoprene", "water shoes"), ("orange", "leather", "sandals"),
    ("lime", "mesh", "athletic shoes"), ("aqua", "fabric", "slippers"), ("periwinkle", "suede", "loafers"),
    ("maroon", "leather", "dress shoes"), ("teal", "mesh", "sneakers"), ("slate", "nubuck", "boots"),
    ("taupe", "leather", "pumps"), ("cognac", "leather", "oxfords"), ("espresso", "suede", "loafers"),
    ("pewter", "metallic", "heels"), ("bronze", "leather", "sandals"), ("copper", "suede", "moccasins"),
    ("champagne", "fabric", "flats"), ("platinum", "metallic", "sneakers"), ("steel", "mesh", "athletic shoes"),
    ("burgundy", "suede", "boots"), ("plum", "velvet", "slippers"), ("lavender", "fabric", "flats"),
    ("sage", "canvas", "slip-ons"), ("fern", "mesh", "running shoes"), ("emerald", "leather", "dress shoes"),
    ("sapphire", "satin", "heels"), ("topaz", "leather", "sandals"), ("amethyst", "fabric", "slippers"),
    ("turquoise", "turquoise", "loafers"), ("aquamarine", "mesh", "sneakers"), ("sky", "canvas", "slip-ons"),
    ("navy", "leather", "dress shoes"), ("denim", "denim", "sneakers"), ("charcoal", "suede", "desert boots"),
]

CITY_PREFIXES = [
    "", "North ", "South ", "East ", "West ", "Upper ", "Lower ", "Lake ", "Port ", "Fort ",
]
CITY_SUFFIXES = [
    "", " Heights", " Springs", " Valley", " Ridge", " Falls", " Point", " Harbor", " Park", " Village",
]

BRAND_PART_A = [
    "shu", "zet", "nova", "stride", "urban", "flex", "vibe", "peak", "luma", "terra",
    "aero", "zen", "prime", "alto", "cora", "drift", "pulse", "vanta", "sola", "quanta",
]
BRAND_PART_B = [
    "max", "line", "core", "craft", "fit", "edge", "step", "flow", "walk", "wear",
    "trail", "form", "vault", "zone", "spark", "shift", "glide", "path", "crest", "forge",
]
BRAND_PART_C = [
    "a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
    "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
]

PRODUCT_STYLE_WORDS = [
    "Classic", "Modern", "Premium", "Everyday", "Urban", "Outdoor", "Commuter", "Comfort", "Signature", "Performance",
]
PRODUCT_MODEL_WORDS = [
    "Alpha", "Beta", "Core", "Prime", "Pulse", "Edge", "Swift", "Ultra", "Pro", "Plus",
    "Line", "Series", "Nova", "Aero", "Motion", "Stride", "Trail", "Studio", "Mode", "Craft",
]


@dataclass
class ExistingData:
    ids_by_table: Dict[str, Set[int]]
    city_names: Set[str]
    city_zipcodes: Set[str]
    supplier_names: Set[str]
    product_names: Set[str]
    company_names: Set[str]
    warehouse_names: Set[str]
    phones_global: Set[str]
    emails_global: Set[str]
    inventory_pairs: Set[Tuple[int, int]]
    suppliesbranch_pairs: Set[Tuple[int, int]]
    transportsfrom_pairs: Set[Tuple[int, int]]
    supplies_pk: Set[Tuple[int, int, date]]


def generate_serial_ids(existing_ids: Set[int], amount: int, start: int = SERIAL_START) -> List[int]:
    if amount < 0:
        raise ValueError("amount cannot be negative")

    current = max(existing_ids, default=start - 1)
    if current < start - 1:
        current = start - 1

    results: List[int] = []
    next_id = current + 1
    while len(results) < amount:
        if next_id not in existing_ids:
            existing_ids.add(next_id)
            results.append(next_id)
        next_id += 1
    return results


def random_date_between(start_date: date, end_date: date) -> date:
    delta_days = (end_date - start_date).days
    if delta_days <= 0:
        return start_date
    return start_date + timedelta(days=random.randint(0, delta_days))


def random_past_date(min_years_ago: int = 1, max_years_ago: int = 10) -> date:
    today = date.today()
    start = today - timedelta(days=365 * max_years_ago)
    end = today - timedelta(days=365 * min_years_ago)
    return random_date_between(start, end)


def random_delivery_date(max_years_ago: int = 5) -> date:
    today = date.today()
    start = today - timedelta(days=365 * max_years_ago)
    return random_date_between(start, today)


def random_phone(existing_phones: Set[str], max_attempts: int = MAX_UNIQUE_ATTEMPTS) -> str:
    for _ in range(max_attempts):
        value = "05" + "".join(random.choices(string.digits, k=8))
        if value not in existing_phones:
            existing_phones.add(value)
            return value
    raise RuntimeError("Failed generating unique phone numbers within max attempts.")


def random_email(existing_emails: Set[str], max_attempts: int = MAX_UNIQUE_ATTEMPTS) -> str:
    alphabet = string.ascii_lowercase + string.digits
    for _ in range(max_attempts):
        local_len = random.randint(6, 12)
        local_part = "".join(random.choices(alphabet, k=local_len))
        value = f"{local_part}@gmail.com"
        if value not in existing_emails:
            existing_emails.add(value)
            return value
    raise RuntimeError("Failed generating unique emails within max attempts.")


def next_city_name(existing_city_names: Set[str], index: int) -> str:
    base_name = CITY_NAMES[index % len(CITY_NAMES)]
    city_base, state_code = [part.strip() for part in base_name.split(",", 1)]

    tier = index // len(CITY_NAMES)
    prefix = CITY_PREFIXES[tier % len(CITY_PREFIXES)]
    suffix = CITY_SUFFIXES[(tier // len(CITY_PREFIXES)) % len(CITY_SUFFIXES)]

    city_variant = f"{prefix}{city_base}{suffix}".strip()
    candidate = f"{city_variant}, {state_code}"

    if candidate in existing_city_names:
        # Keep required format "City Name, ST" while guaranteeing uniqueness at high volume.
        alt = 2
        while True:
            alt_prefix = CITY_PREFIXES[(tier + alt) % len(CITY_PREFIXES)]
            alt_suffix = CITY_SUFFIXES[((tier + alt) // len(CITY_PREFIXES)) % len(CITY_SUFFIXES)]
            candidate = f"{alt_prefix}{city_base}{alt_suffix}, {state_code}".strip()
            if candidate not in existing_city_names:
                break
            alt += 1

    existing_city_names.add(candidate)
    return candidate


def next_city_zip(existing_zipcodes: Set[str], index: int) -> str:
    """Generate XXXX-XXXX format zip codes"""
    while True:
        part1 = str(random.randint(10000, 99999))[:4]
        part2 = str(random.randint(10000, 99999))[:4]
        value = f"{part1}-{part2}"
        if value not in existing_zipcodes:
            existing_zipcodes.add(value)
            return value


def random_supplier_name(existing_supplier_names: Set[str], max_attempts: int = MAX_UNIQUE_ATTEMPTS) -> str:
    """Generate supplier names in invented-name style, ending with Inc."""
    for _ in range(max_attempts):
        name = f"{random.choice(BRAND_PART_A)}{random.choice(BRAND_PART_B)}{random.choice(BRAND_PART_C)}".capitalize()
        value = f"{name} Inc."
        if value not in existing_supplier_names:
            existing_supplier_names.add(value)
            return value
    raise RuntimeError("Failed generating unique supplier names within max attempts.")


def random_product_name(existing_product_names: Set[str], max_attempts: int = MAX_UNIQUE_ATTEMPTS) -> str:
    """Generate realistic footwear product names with large variety."""
    for _ in range(max_attempts):
        color, material, shoe_type = random.choice(PRODUCT_NAMES_BASE)
        style = random.choice(PRODUCT_STYLE_WORDS)
        model = random.choice(PRODUCT_MODEL_WORDS)
        value = f"{color.capitalize()} {material.capitalize()} {shoe_type.capitalize()} {style} {model}"
        if value not in existing_product_names:
            existing_product_names.add(value)
            return value
    raise RuntimeError("Failed generating unique product names within max attempts.")


def random_company_name(existing_company_names: Set[str], max_attempts: int = MAX_UNIQUE_ATTEMPTS) -> str:
    """Generate shipping company names ending with Inc."""
    for _ in range(max_attempts):
        value = f"{random.choice(BRAND_PART_A).capitalize()}{random.choice(BRAND_PART_B).capitalize()}{random.choice(BRAND_PART_C).upper()} Logistics Inc."
        if value not in existing_company_names:
            existing_company_names.add(value)
            return value
    raise RuntimeError("Failed generating unique company names within max attempts.")


def random_warehouse_name(existing_warehouse_names: Set[str], max_attempts: int = MAX_UNIQUE_ATTEMPTS) -> str:
    """Generate warehouse names with high uniqueness."""
    warehouse_prefixes = [
        "Central", "North", "South", "East", "West", "Northeast", "Northwest", "Southeast",
        "Southwest", "Midwest", "Regional", "Hub", "Distribution", "Mega", "Super", "Prime",
    ]
    warehouse_suffixes = [
        "Depot", "Facility", "Terminal", "Center", "Plaza", "Complex", "Station", "Base",
    ]
    for _ in range(max_attempts):
        code = random.randint(100, 9999)
        value = f"{random.choice(warehouse_prefixes)} {random.choice(warehouse_suffixes)} {code}"
        if value not in existing_warehouse_names:
            existing_warehouse_names.add(value)
            return value
    raise RuntimeError("Failed generating unique warehouse names within max attempts.")


def random_price() -> Decimal:
    """Generate prices as decimal numbers between $10 and $500"""
    cents = random.randint(1000, 50000)
    return Decimal(cents) / Decimal(100)


def random_size_range() -> str:
    """Generate size ranges as JSON format"""
    start = random.randint(35, 43)
    end = random.randint(start, min(start + 4, 45))
    sizes = list(range(start, end + 1))
    return str(sizes).replace("'", '"')  # Convert to JSON array format


def random_address(city_name: str) -> str:
    """Generate addresses in format: 'Number Street St, City Name'"""
    streets = [
        "Main", "Oak", "Elm", "Maple", "Pine", "Cedar", "Birch", "Spruce",
        "First", "Second", "Third", "Fourth", "Fifth", "Market", "Central",
        "King", "Queen", "Prince", "Duke", "Tower", "Park", "Hill", "Lake",
    ]
    street_types = ["St", "Ave", "Rd", "Blvd", "Dr", "Ln", "Ct", "Pl"]
    
    number = random.randint(1, 500)
    street = random.choice(streets)
    street_type = random.choice(street_types)
    return f"{number} {street} {street_type}, {city_name}"


def status_from_quantities(quantity: int, min_quantity: int) -> str:
    if quantity == 0:
        return "out_of_stock"
    if quantity <= min_quantity:
        return "low"
    return "in_stock"


def get_db_connection():
    """Create a PostgreSQL connection using environment variables."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", os.getenv("DB_NAME_SECRET", "MiniProjectDB")),
        user=os.getenv("DB_USER", os.getenv("DB_USER_SECRET", "DBProject")),
        password=os.getenv("DB_PASSWORD", os.getenv("DB_PASSWORD_SECRET", "Tamark05")),
    )


def fetch_single_column_set(cursor, query: str) -> Set:
    cursor.execute(query)
    return {row[0] for row in cursor.fetchall()}


def fetch_tuple_set(cursor, query: str) -> Set[Tuple]:
    cursor.execute(query)
    return set(cursor.fetchall())


def load_existing_data(cursor) -> ExistingData:
    ids_by_table = {
        "city": set(),
        "supplier": fetch_single_column_set(cursor, "SELECT supplier_id FROM supplier"),
        "product": fetch_single_column_set(cursor, "SELECT product_id FROM product"),
        "shippingcompany": fetch_single_column_set(cursor, "SELECT company_id FROM shippingcompany"),
        "branch": fetch_single_column_set(cursor, "SELECT branch_id FROM branch"),
        "employee": fetch_single_column_set(cursor, "SELECT employee_id FROM employee"),
        "warehouse": fetch_single_column_set(cursor, "SELECT warehouse_id FROM warehouse"),
        "inventory": fetch_single_column_set(cursor, "SELECT inventory_id FROM inventory"),
    }

    cursor.execute("SELECT city_name, zipcode FROM city")
    city_rows = cursor.fetchall()
    city_names = {row[0] for row in city_rows}
    city_zipcodes = {row[1] for row in city_rows}

    supplier_names = fetch_single_column_set(cursor, "SELECT supplier_name FROM supplier")
    product_names = fetch_single_column_set(cursor, "SELECT product_name FROM product")
    company_names = fetch_single_column_set(cursor, "SELECT company_name FROM shippingcompany")
    warehouse_names = fetch_single_column_set(cursor, "SELECT warehouse_name FROM warehouse")

    phones_global: Set[str] = set()
    for q in (
        "SELECT phone FROM supplier",
        "SELECT phone FROM branch",
        "SELECT employee_phone FROM employee",
        "SELECT company_phone FROM shippingcompany",
    ):
        phones_global.update(fetch_single_column_set(cursor, q))

    emails_global: Set[str] = set()
    for q in (
        "SELECT email FROM supplier",
        "SELECT employee_email FROM employee",
        "SELECT company_email FROM shippingcompany",
    ):
        emails_global.update(fetch_single_column_set(cursor, q))

    inventory_pairs = fetch_tuple_set(cursor, "SELECT warehouse_id, product_id FROM inventory")
    suppliesbranch_pairs = fetch_tuple_set(cursor, "SELECT branch_id, warehouse_id FROM suppliesbranch")
    transportsfrom_pairs = fetch_tuple_set(cursor, "SELECT warehouse_id, company_id FROM transportsfrom")
    supplies_pk = fetch_tuple_set(
        cursor,
        "SELECT supplier_id, inventory_id, delivery_time FROM supplies",
    )

    return ExistingData(
        ids_by_table=ids_by_table,
        city_names=city_names,
        city_zipcodes=city_zipcodes,
        supplier_names=supplier_names,
        product_names=product_names,
        company_names=company_names,
        warehouse_names=warehouse_names,
        phones_global=phones_global,
        emails_global=emails_global,
        inventory_pairs=inventory_pairs,
        suppliesbranch_pairs=suppliesbranch_pairs,
        transportsfrom_pairs=transportsfrom_pairs,
        supplies_pk=supplies_pk,
    )


def generate_city_rows(count: int, existing: ExistingData) -> List[Tuple[str, str, str]]:
    rows: List[Tuple[str, str, str]] = []
    for index in range(count):
        city_name = next_city_name(existing.city_names, index)
        zipcode = next_city_zip(existing.city_zipcodes, index)
        region = random.choice(REGIONS)
        rows.append((city_name, zipcode, region))
    return rows


def generate_supplier_rows(supplier_ids: Sequence[int], existing: ExistingData) -> List[Tuple]:
    rows: List[Tuple] = []
    city_names_list = list(existing.city_names) if existing.city_names else CITY_NAMES
    for supplier_id in supplier_ids:
        supplier_name = random_supplier_name(existing.supplier_names)
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        contact_person = f"{first_name} {last_name}"
        phone = random_phone(existing.phones_global)
        email = random_email(existing.emails_global)
        city_name = random.choice(city_names_list)
        supplier_address = random_address(city_name)
        rows.append((supplier_id, supplier_name, contact_person, phone, email, supplier_address))
    return rows


def generate_product_rows(product_ids: Sequence[int], existing: ExistingData) -> List[Tuple]:
    rows: List[Tuple] = []
    for product_id in product_ids:
        product_name = random_product_name(existing.product_names)
        category = random.choice(CATEGORIES)
        start = random.randint(35, 43)
        end = random.randint(start, min(start + 4, 45))
        size_range = list(range(start, end + 1))
        price = random_price()
        rows.append((product_id, product_name, category, Json(size_range), price))
    return rows


def generate_shippingcompany_rows(company_ids: Sequence[int], existing: ExistingData) -> List[Tuple]:
    rows: List[Tuple] = []
    city_sample_pool = list(existing.city_names)
    for company_id in company_ids:
        company_name = random_company_name(existing.company_names)
        company_phone = random_phone(existing.phones_global)
        company_email = random_email(existing.emails_global)

        # Ensure JSONB array is non-empty.
        sample_regions = random.sample(REGIONS, k=random.randint(1, min(3, len(REGIONS))))
        if city_sample_pool and random.random() < 0.5:
            city_label = random.choice(city_sample_pool)
            service_regions = sample_regions + [city_label]
        else:
            service_regions = sample_regions

        rows.append((company_id, company_name, company_phone, company_email, Json(service_regions)))
    return rows


def generate_branch_rows(
    branch_ids: Sequence[int],
    city_name_pool: Sequence[str],
    existing: ExistingData,
) -> List[Tuple]:
    rows: List[Tuple] = []
    for branch_id in branch_ids:
        city_name = random.choice(city_name_pool)
        branch_address = random_address(city_name)
        phone = random_phone(existing.phones_global)
        opening_date = random_past_date(1, 10)
        rows.append((branch_id, branch_address, phone, opening_date, city_name))
    return rows


def generate_employee_rows(
    employee_ids: Sequence[int],
    branch_id_pool: Sequence[int],
    city_name_pool: Sequence[str],
    existing: ExistingData,
) -> List[Tuple]:
    rows: List[Tuple] = []
    used_names: Set[str] = set()
    
    for employee_id in employee_ids:
        # Ensure unique employee names by tracking used combinations
        max_attempts = 100
        for _ in range(max_attempts):
            first_name = random.choice(FIRST_NAMES)
            last_name = random.choice(LAST_NAMES)
            full_name = f"{first_name} {last_name}"
            if full_name not in used_names:
                used_names.add(full_name)
                break
        
        employee_phone = random_phone(existing.phones_global)
        employee_email = random_email(existing.emails_global)
        hire_date = random_past_date(1, 10)
        branch_id = random.choice(branch_id_pool)
        city_name = random.choice(city_name_pool)
        rows.append(
            (
                employee_id,
                first_name,
                last_name,
                employee_phone,
                employee_email,
                hire_date,
                branch_id,
                city_name,
            )
        )
    return rows


def generate_warehouse_rows(
    warehouse_ids: Sequence[int],
    employee_id_pool: Sequence[int],
    city_name_pool: Sequence[str],
    existing: ExistingData,
) -> List[Tuple]:
    rows: List[Tuple] = []
    for warehouse_id in warehouse_ids:
        warehouse_name = random_warehouse_name(existing.warehouse_names)
        capacity = random.randint(100, 20_000)
        employee_id = random.choice(employee_id_pool)
        city_name = random.choice(city_name_pool)
        rows.append((warehouse_id, warehouse_name, capacity, employee_id, city_name))
    return rows


def unique_pair_samples(
    left_pool: Sequence[int],
    right_pool: Sequence[int],
    existing_pairs: Set[Tuple[int, int]],
    amount: int,
    max_attempts: int = MAX_UNIQUE_ATTEMPTS,
) -> List[Tuple[int, int]]:
    results: List[Tuple[int, int]] = []
    new_pairs: Set[Tuple[int, int]] = set()
    attempts = 0

    possible_space = len(left_pool) * len(right_pool)
    unavailable = len(existing_pairs)
    if possible_space - unavailable < amount:
        raise RuntimeError(
            "Not enough unique pair combinations available for requested amount."
        )

    while len(results) < amount:
        attempts += 1
        if attempts > max_attempts * max(1, amount):
            raise RuntimeError("Exceeded max attempts while generating unique pairs.")
        pair = (random.choice(left_pool), random.choice(right_pool))
        if pair in existing_pairs or pair in new_pairs:
            continue
        new_pairs.add(pair)
        results.append(pair)

    existing_pairs.update(new_pairs)
    return results


def generate_inventory_rows(
    inventory_ids: Sequence[int],
    warehouse_id_pool: Sequence[int],
    product_id_pool: Sequence[int],
    existing: ExistingData,
) -> List[Tuple]:
    pairs = unique_pair_samples(
        warehouse_id_pool,
        product_id_pool,
        existing.inventory_pairs,
        len(inventory_ids),
    )

    rows: List[Tuple] = []
    for inventory_id, (warehouse_id, product_id) in zip(inventory_ids, pairs):
        quantity = random.randint(0, 800)
        min_quantity = random.randint(0, quantity)
        status = status_from_quantities(quantity, min_quantity)
        shelf_location = f"{random.choice(string.ascii_uppercase)}-{random.randint(1, 60)}-{random.randint(1, 9)}"

        # Defensive check to guarantee enum logic and constraints.
        if status not in STATUSES:
            raise RuntimeError("Generated invalid status for inventory.")

        rows.append(
            (
                inventory_id,
                quantity,
                shelf_location,
                status,
                min_quantity,
                warehouse_id,
                product_id,
            )
        )
    return rows


def generate_suppliesbranch_rows(
    branch_id_pool: Sequence[int],
    warehouse_id_pool: Sequence[int],
    existing: ExistingData,
    amount: int,
) -> List[Tuple[int, int]]:
    return unique_pair_samples(
        branch_id_pool,
        warehouse_id_pool,
        existing.suppliesbranch_pairs,
        amount,
    )


def generate_transportsfrom_rows(
    warehouse_id_pool: Sequence[int],
    company_id_pool: Sequence[int],
    existing: ExistingData,
    amount: int,
) -> List[Tuple[int, int]]:
    return unique_pair_samples(
        warehouse_id_pool,
        company_id_pool,
        existing.transportsfrom_pairs,
        amount,
    )


def generate_supplies_rows(
    supplier_id_pool: Sequence[int],
    inventory_id_pool: Sequence[int],
    existing: ExistingData,
    amount: int,
    max_attempts: int = MAX_UNIQUE_ATTEMPTS,
) -> List[Tuple[date, int, int]]:
    rows: List[Tuple[date, int, int]] = []
    new_pk: Set[Tuple[int, int, date]] = set()
    attempts = 0

    while len(rows) < amount:
        attempts += 1
        if attempts > max_attempts * max(1, amount):
            raise RuntimeError("Exceeded max attempts while generating SUPPLIES rows.")

        supplier_id = random.choice(supplier_id_pool)
        inventory_id = random.choice(inventory_id_pool)
        delivery_time = random_delivery_date(5)
        key = (supplier_id, inventory_id, delivery_time)

        if key in existing.supplies_pk or key in new_pk:
            continue

        new_pk.add(key)
        rows.append((delivery_time, supplier_id, inventory_id))

    existing.supplies_pk.update(new_pk)
    return rows


def insert_batch(cursor, sql: str, rows: Sequence[Tuple]) -> int:
    if not rows:
        return 0
    cursor.executemany(sql, rows)
    return len(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Populate PostgreSQL with random realistic data.")
    parser.add_argument("--seed", type=int, default=None, help="Optional random seed for reproducibility")

    for table_name, default_count in DEFAULT_COUNTS.items():
        parser.add_argument(
            f"--count-{table_name}",
            type=int,
            default=default_count,
            help=f"Number of new rows to insert for {table_name}",
        )
    return parser.parse_args()


def build_counts(args: argparse.Namespace) -> Dict[str, int]:
    counts = {}
    for table_name in DEFAULT_COUNTS:
        value = getattr(args, f"count_{table_name}")
        if value < 0:
            raise ValueError(f"Count for {table_name} cannot be negative.")
        counts[table_name] = value
    return counts


def main() -> None:
    args = parse_args()
    if args.seed is not None:
        random.seed(args.seed)

    counts = build_counts(args)

    summary = {name: 0 for name in DEFAULT_COUNTS}

    conn = None
    try:
        conn = get_db_connection()
        conn.autocommit = False

        with conn.cursor() as cursor:
            existing = load_existing_data(cursor)

            # 1) CITY (no integer PK column).
            city_rows = generate_city_rows(counts["city"], existing)
            summary["city"] = insert_batch(
                cursor,
                "INSERT INTO city (city_name, zipcode, region) VALUES (%s, %s, %s)",
                city_rows,
            )
            new_city_names = [row[0] for row in city_rows]
            existing.city_names.update(new_city_names)
            existing.city_zipcodes.update(row[1] for row in city_rows)

            # 2) SUPPLIER
            supplier_ids = generate_serial_ids(existing.ids_by_table["supplier"], counts["supplier"])
            supplier_rows = generate_supplier_rows(supplier_ids, existing)
            summary["supplier"] = insert_batch(
                cursor,
                """
                INSERT INTO supplier
                (supplier_id, supplier_name, contact_person, phone, email, supplier_address)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                supplier_rows,
            )

            # 3) PRODUCT
            product_ids = generate_serial_ids(existing.ids_by_table["product"], counts["product"])
            product_rows = generate_product_rows(product_ids, existing)
            summary["product"] = insert_batch(
                cursor,
                """
                INSERT INTO product
                (product_id, product_name, category, size_range, price)
                VALUES (%s, %s, %s, %s, %s)
                """,
                product_rows,
            )

            # 4) SHIPPINGCOMPANY
            company_ids = generate_serial_ids(existing.ids_by_table["shippingcompany"], counts["shippingcompany"])
            shipping_rows = generate_shippingcompany_rows(company_ids, existing)
            summary["shippingcompany"] = insert_batch(
                cursor,
                """
                INSERT INTO shippingcompany
                (company_id, company_name, company_phone, company_email, service_regions)
                VALUES (%s, %s, %s, %s, %s)
                """,
                shipping_rows,
            )

            # Parent pools include existing + new values to keep FK assignments valid.
            city_name_pool = list(existing.city_names)
            branch_id_pool_existing = list(existing.ids_by_table["branch"])
            employee_id_pool_existing = list(existing.ids_by_table["employee"])
            warehouse_id_pool_existing = list(existing.ids_by_table["warehouse"])
            product_id_pool = list(existing.ids_by_table["product"]) + product_ids
            supplier_id_pool = list(existing.ids_by_table["supplier"]) + supplier_ids
            company_id_pool = list(existing.ids_by_table["shippingcompany"]) + company_ids

            # 5) BRANCH
            branch_ids = generate_serial_ids(existing.ids_by_table["branch"], counts["branch"])
            branch_rows = generate_branch_rows(branch_ids, city_name_pool, existing)
            summary["branch"] = insert_batch(
                cursor,
                """
                INSERT INTO branch
                (branch_id, branch_address, phone, opening_date, city_name)
                VALUES (%s, %s, %s, %s, %s)
                """,
                branch_rows,
            )

            # 6) EMPLOYEE
            employee_ids = generate_serial_ids(existing.ids_by_table["employee"], counts["employee"])
            branch_id_pool = branch_id_pool_existing + branch_ids
            employee_rows = generate_employee_rows(
                employee_ids,
                branch_id_pool,
                city_name_pool,
                existing,
            )
            summary["employee"] = insert_batch(
                cursor,
                """
                INSERT INTO employee
                (employee_id, first_name, last_name, employee_phone, employee_email, hire_date, branch_id, city_name)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                employee_rows,
            )

            # 7) WAREHOUSE
            warehouse_ids = generate_serial_ids(existing.ids_by_table["warehouse"], counts["warehouse"])
            employee_id_pool = employee_id_pool_existing + employee_ids
            warehouse_rows = generate_warehouse_rows(
                warehouse_ids,
                employee_id_pool,
                city_name_pool,
                existing,
            )
            summary["warehouse"] = insert_batch(
                cursor,
                """
                INSERT INTO warehouse
                (warehouse_id, warehouse_name, capacity, employee_id, city_name)
                VALUES (%s, %s, %s, %s, %s)
                """,
                warehouse_rows,
            )

            # 8) INVENTORY
            inventory_ids = generate_serial_ids(existing.ids_by_table["inventory"], counts["inventory"])
            warehouse_id_pool = warehouse_id_pool_existing + warehouse_ids
            inventory_rows = generate_inventory_rows(
                inventory_ids,
                warehouse_id_pool,
                product_id_pool,
                existing,
            )
            summary["inventory"] = insert_batch(
                cursor,
                """
                INSERT INTO inventory
                (inventory_id, quantity, shelf_location, status, min_quantity, warehouse_id, product_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                inventory_rows,
            )

            # 9) SUPPLIESBRANCH
            suppliesbranch_rows = generate_suppliesbranch_rows(
                branch_id_pool,
                warehouse_id_pool,
                existing,
                counts["suppliesbranch"],
            )
            summary["suppliesbranch"] = insert_batch(
                cursor,
                "INSERT INTO suppliesbranch (branch_id, warehouse_id) VALUES (%s, %s)",
                suppliesbranch_rows,
            )

            # 10) TRANSPORTSFROM
            transportsfrom_rows = generate_transportsfrom_rows(
                warehouse_id_pool,
                company_id_pool,
                existing,
                counts["transportsfrom"],
            )
            summary["transportsfrom"] = insert_batch(
                cursor,
                "INSERT INTO transportsfrom (warehouse_id, company_id) VALUES (%s, %s)",
                transportsfrom_rows,
            )

            # 11) SUPPLIES
            inventory_id_pool = list(existing.ids_by_table["inventory"]) + inventory_ids
            supplies_rows = generate_supplies_rows(
                supplier_id_pool,
                inventory_id_pool,
                existing,
                counts["supplies"],
            )
            summary["supplies"] = insert_batch(
                cursor,
                "INSERT INTO supplies (delivery_time, supplier_id, inventory_id) VALUES (%s, %s, %s)",
                supplies_rows,
            )

        conn.commit()

        print("Data population completed successfully.")
        print("Inserted rows summary:")
        for table_name in (
            "city",
            "supplier",
            "product",
            "shippingcompany",
            "branch",
            "employee",
            "warehouse",
            "inventory",
            "suppliesbranch",
            "transportsfrom",
            "supplies",
        ):
            print(f"- {table_name}: {summary[table_name]}")

    except (OperationalError, RuntimeError, ValueError, psycopg2.Error) as exc:
        if conn is not None:
            conn.rollback()
        print("Data population failed. Transaction rolled back.")
        print(f"Reason: {exc}")
        raise
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
