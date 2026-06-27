
DROP TABLE IF EXISTS student;

-- Creating a student table database
CREATE TABLE student(
    student_id SERIAL PRIMARY KEY,
    first_name TEXT NOT NULL ,
    last_name TEXT NOT NULL,
    check_in_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_name UNIQUE (first_name, last_name)
);

-- We need to insert at least two students
INSERT INTO student ( first_name, last_name)
VALUES ( 'Aayush', 'Bashyal');

INSERT INTO student ( first_name, last_name)
VALUES ( 'Tenzin', 'Buthi');

DROP TABLE IF EXISTS courses;
CREATE TABLE courses(
    course_id SERIAL PRIMARY KEY,
    course_name TEXT NOT NULL UNIQUE
);

DROP TABLE IF EXISTS skills;

CREATE TABLE skills(
    skillset_id SERIAL PRIMARY KEY,
    technical_skill TEXT NOT NULL UNIQUE,
    interpersonal_skill TEXT NOT NULL UNIQUE
);


DROP TABLE IF EXISTS student_courses;
CREATE TABLE student_courses(
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);
DROP TABLE IF EXISTS student_skills;
CREATE TABLE student_skills(
    student_id INT NOT NULL,
    skillset_id INT NOT NULL,
    PRIMARY KEY (student_id, skillset_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (skillset_id) REFERENCES skills(skillset_id)
);



DROP TABLE IF EXISTS jobs;
CREATE TABLE jobs(
    job_id SERIAL PRIMARY KEY,
    job_title TEXT NOT NULL UNIQUE,
    company_name TEXT NOT NULL UNIQUE
);

DROP TABLE IF EXISTS job_requirements_courses;
CREATE TABLE job_requirements_courses(
    job_id SERIAL PRIMARY KEY,
    course_id INT NOT NULL,
    FOREIGN KEY (job_id) REFERENCES jobs(job_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

DROP TABLE IF EXISTS job_requirements_skills;
CREATE TABLE job_requirements_skills(
    requirement_id SERIAL PRIMARY KEY,
    job_id INT NOT NULL,
    skillset_id INT NOT NULL,
    FOREIGN KEY (job_id) REFERENCES jobs(job_id),
    FOREIGN KEY (skillset_id) REFERENCES skills(skillset_id)
);





