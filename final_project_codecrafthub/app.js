const express = require("express");
const fs = require("fs").promises;
const path = require("path");

const app = express();
const PORT = 5000;

// Path to JSON data file
const DATA_FILE = path.join(__dirname, "courses.json");

// Middleware to parse JSON body requests
app.use(express.json());

// Serve static files from project root
app.use(express.static(__dirname));

// --------------------------------------------
// Helper Functions
// --------------------------------------------

// Load courses from JSON file or create empty file if missing
async function loadCourses() {
  try {
    const data = await fs.readFile(DATA_FILE, "utf-8");
    return JSON.parse(data);
  } catch (err) {
    if (err.code === "ENOENT") {
      // File not found, create empty array file
      await saveCourses([]);
      return [];
    }
    throw err; // Propagate other errors
  }
}

// Save courses array to JSON file
async function saveCourses(courses) {
  const data = JSON.stringify(courses, null, 2); // Pretty JSON
  await fs.writeFile(DATA_FILE, data, "utf-8");
}

// Generate next course ID (max existing ID + 1)
function getNextId(courses) {
  if (courses.length === 0) return 1;
  return Math.max(...courses.map((c) => c.id)) + 1;
}

// Generate current timestamp string in "YYYY-MM-DD HH:mm:ss" format
function getCurrentTimestamp() {
  const now = new Date();

  // Helper pad function
  const pad = (num) => num.toString().padStart(2, "0");

  return (
    `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())} ` +
    `${pad(now.getHours())}:${pad(now.getMinutes())}:${pad(now.getSeconds())}`
  );
}

// Validate status field
const validStatuses = ["Not Started", "In Progress", "Completed"];
function isValidStatus(status) {
  return validStatuses.includes(status);
}

// Validate date format YYYY-MM-DD using regex
function isValidDate(dateString) {
  // Simple regex for YYYY-MM-DD, does not check date correctness fully
  return /^\d{4}-\d{2}-\d{2}$/.test(dateString);
}

// --------------------------------------------
// Routes - Course CRUD operations
// --------------------------------------------

// @route   POST /api/courses
// @desc    Create a new course
app.post("/api/courses", async (req, res) => {
  try {
    const { name, description, target_date, status } = req.body;

    // Validate required fields
    if (!name || !description || !target_date || !status) {
      return res.status(400).json({
        error:
          "All fields (name, description, target_date, status) are required.",
      });
    }

    // Validate target_date format
    if (!isValidDate(target_date)) {
      return res
        .status(400)
        .json({ error: "Invalid date format. Use YYYY-MM-DD." });
    }

    // Validate status value
    if (!isValidStatus(status)) {
      return res.status(400).json({
        error: `Invalid status. Must be one of: ${validStatuses.join(", ")}`,
      });
    }

    // Load existing courses
    const courses = await loadCourses();

    // Generate new ID and timestamp
    const id = getNextId(courses);
    const created_at = getCurrentTimestamp();

    // Create new course object
    const newCourse = {
      id,
      name,
      description,
      target_date,
      status,
      created_at,
    };

    // Add to the courses list and save
    courses.push(newCourse);
    await saveCourses(courses);

    // Respond with 201 Created and new course data
    res.status(201).json(newCourse);
  } catch (err) {
    console.error("Failed to create course:", err);
    res
      .status(500)
      .json({ error: "Internal server error while creating course." });
  }
});

// @route   GET /api/courses
// @desc    Get all courses
app.get("/api/courses", async (req, res) => {
  try {
    const courses = await loadCourses();
    res.json(courses);
  } catch (err) {
    console.error("Failed to read courses:", err);
    res
      .status(500)
      .json({ error: "Internal server error while fetching courses." });
  }
});

// @route   GET /api/courses/:id
// @desc    Get a course by ID
app.get("/api/courses/:id", async (req, res) => {
  try {
    const id = parseInt(req.params.id);
    if (isNaN(id)) return res.status(400).json({ error: "Invalid course ID." });

    const courses = await loadCourses();
    const course = courses.find((c) => c.id === id);

    if (!course) {
      return res.status(404).json({ error: "Course not found." });
    }

    res.json(course);
  } catch (err) {
    console.error("Failed to fetch course:", err);
    res
      .status(500)
      .json({ error: "Internal server error while fetching course." });
  }
});

// @route   PUT /api/courses/:id
// @desc    Update a course by ID
app.put("/api/courses/:id", async (req, res) => {
  try {
    const id = parseInt(req.params.id);
    if (isNaN(id)) return res.status(400).json({ error: "Invalid course ID." });

    const { name, description, target_date, status } = req.body;

    if (!name || !description || !target_date || !status) {
      return res.status(400).json({
        error:
          "All fields (name, description, target_date, status) are required.",
      });
    }

    if (!isValidDate(target_date)) {
      return res
        .status(400)
        .json({ error: "Invalid date format. Use YYYY-MM-DD." });
    }

    if (!isValidStatus(status)) {
      return res.status(400).json({
        error: `Invalid status. Must be one of: ${validStatuses.join(", ")}`,
      });
    }

    const courses = await loadCourses();
    const index = courses.findIndex((c) => c.id === id);

    if (index === -1) {
      return res.status(404).json({ error: "Course not found." });
    }

    courses[index] = {
      ...courses[index],
      name,
      description,
      target_date,
      status,
    };
    await saveCourses(courses);

    res.json(courses[index]);
  } catch (err) {
    console.error("Failed to update course:", err);
    res
      .status(500)
      .json({ error: "Internal server error while updating course." });
  }
});

// @route   DELETE /api/courses/:id
// @desc    Delete a course by ID
app.delete("/api/courses/:id", async (req, res) => {
  try {
    const id = parseInt(req.params.id);
    if (isNaN(id)) return res.status(400).json({ error: "Invalid course ID." });

    const courses = await loadCourses();
    const index = courses.findIndex((c) => c.id === id);

    if (index === -1) {
      return res.status(404).json({ error: "Course not found." });
    }

    courses.splice(index, 1);
    await saveCourses(courses);

    res.json({ message: "Course deleted successfully." });
  } catch (err) {
    console.error("Failed to delete course:", err);
    res
      .status(500)
      .json({ error: "Internal server error while deleting course." });
  }
});

// Start server
app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});
