CREATE DATABASE IF NOT EXISTS my_chatbot;
USE my_chatbot;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS faqs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question VARCHAR(255),
    answer TEXT
);

CREATE TABLE IF NOT EXISTS chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_email VARCHAR(100),
    message TEXT,
    response TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample FAQ entries (edit or add more as needed)
INSERT INTO faqs (question, answer) VALUES
('what is bca', 'BCA is a 3-year undergraduate program focused on computer applications.'),
('what is btech', 'B.Tech is a 4-year undergraduate engineering program with branches such as CSE, ECE, ME.'),
('admission process', 'Apply online via the official admission portal. Submit required documents and pay application fees.'),
('fees', 'Fees vary by course and year. Contact the admissions office for exact fee structure.'),
('documents required', 'Required documents: 10th & 12th marksheets, ID proof, passport size photos, migration certificate if applicable.'),
('scholarship', 'Scholarships available based on merit and entrance test performance.'),
('contact', 'Email: info@college.edu.in | Phone: +91-9876543210'),
('last date', 'Admission deadlines change yearly. Check the admissions page for current deadlines.');
USE admission_chatbot;
