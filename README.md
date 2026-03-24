# Mini-Project-DB

# Overview

This module models the logistics and supply chain operations of a shoe retail company. It focuses on how products are sourced from suppliers, stored in warehouses, and distributed across branches, while managing inventory, employees, and transportation partners.

# Main Components

Products: Represent the different types of shoes sold by the company, including their attributes such as category and pricing.

Suppliers: External entities that provide products. A product can be supplied by multiple suppliers, allowing flexibility in sourcing.

Warehouses: Facilities used to store inventory before distribution to branches.

Branches: Physical retail locations that receive products from warehouses.

Employees: Staff members working in branches or managing warehouses.

Inventory: Tracks the quantity of each product available in each warehouse.

Shipping Companies: External logistics providers responsible for transportation between warehouses and other locations.

Cities: Represent geographic locations. Cities are used to model the physical placement of branches and warehouses within the system.

# Relationships

Suppliers provide products (many-to-many), allowing multiple sourcing options per product.

Warehouses store inventory records, each representing a specific product and quantity.

Products are tracked within inventory to monitor stock levels across warehouses.

Warehouses supply products to branches.

Shipping companies operate with warehouses to handle transportation logistics.

Employees work at branches, and some employees manage warehouses.

Branches are located in cities, where each branch must belong to exactly one city, and each city can have at most one branch.

Warehouses are located in cities, where each warehouse must belong to exactly one city, and each city can contain multiple warehouses.

# Purpose

The goal of this model is to support efficient inventory management, flexible supplier relationships, and scalable distribution across multiple locations. It enables tracking of product availability, supplier performance, and logistics operations, forming a foundation for further database queries and analysis in later project stages.
