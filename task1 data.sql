CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  full_name VARCHAR(100),
  email VARCHAR(100),
  bio TEXT
);

INSERT INTO users (username, password, full_name, email, bio)
VALUES
('pranay', 'Pranay@@12', 'Pranay Ganagalla', 'pranay@gmail.com', 'CSE student exploring AI/ML'),
('uday', 'Uday@@34', 'Uday Kumar', 'uday@gmail.com', 'Backend developer learning Python'),
('divyesh', 'Divyesh@@56', 'Divyesh Patel', 'divyesh@gmail.com', 'Interested in AI/ML projects'),
('sampath', 'Sampath@@78', 'Sampath R', 'sampath@gmail.com', 'Database and SQL enthusiast'),
('lahari', 'Lahari@@90', 'Lahari V', 'lahari@gmail.com', 'Frontend developer exploring React'),
('ramya', 'Ramya@@21', 'Ramya K', 'ramya@gmail.com', 'Learning data science and visualization'),
('navya', 'Navya@@43', 'Navya S', 'navya@gmail.com', 'Intern working on ML projects'),
('lalitha', 'Lalitha@@65', 'Lalitha R', 'lalitha@gmail.com', 'Backend APIs and Flask enthusiast'),
('joseph', 'Joseph@@87', 'Joseph D', 'joseph@gmail.com', 'Full-stack developer exploring JS'),
('shalani', 'Shalani@@09', 'Shalani P', 'shalani@gmail.com', 'AI/ML projects and Python developer'),
('pravilika', 'Pravilika@@11', 'Pravilika S', 'pravilika@gmail.com', 'Data analytics and visualization'),
('pranick', 'Pranick@@22', 'Pranick V', 'pranick@gmail.com', 'Python and ML beginner'),
('kusuma', 'Kusuma@@33', 'Kusuma R', 'kusuma@gmail.com', 'Backend development projects'),
('ruthika', 'Ruthika@@44', 'Ruthika M', 'ruthika@gmail.com', 'Working on AI & NLP projects');

select * from users