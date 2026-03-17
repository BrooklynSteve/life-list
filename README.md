#CS50 Final Project

Title: Life List
Developer: Stephen Colonna
GitHub: BrooklynSteve
edX: StephenColonna
Location: Bernards, New Jersey, USA
Video Date: 5/1/25


## Foreword

For this project, my original goal was to build a personal homepage inspired by Google Keep - integrating Google Calendar events and a 7-day weather forecast.  I quickly realized the scope was far too ambitions, especially as a beginner.  I decided to focus on building a dynamic list-based tool that emphasizeds usability and visual prioritization - which alone pushed me far beyond my comfort zone.

Over the course of the project, I deepened my understanding not only of course topics like Flask, Jinja, and JavaScript, but also system design principles and real-time data handling between front and back end.  While tools like React would be more suited for highly dynamic apps like Keep, I deliberately chose to work within the CS50 framework.  I'm proud of how much I've learned and built using only the foundational tools covered in the course.

## Project Overview

Life List is a personal organization app built using Python, Flask, SQLite, JavaScript, HTML, CSS, and SortableJS.  It allows users to create draggable notes, manage checklist items inside those notes, and organize them with labels.  The design prioritizes usability and visual feedback with real-time updates.

## Features

- Create, delete, and reorder notes and checklist items using drag-and-drop
- Add checklist items to each note
- Check off items and see instant visual feedback via strike-through
- Assign and remove labels for each note
- Filter notes by label and restore full view
- Save data persistently in SQLite

## Technical Breakdown

### Backend (Flask)

The Flask app defines all routes used to load, add, update, and delete notes, checklist items, and labels.  Most endpoints receive data via POST requests using fetch and handle validation before writingto or querying the SQLite database.  The root route aggregates notes and checklist items and groups them using note_id to be rendered in the HTML.

### HTML with Jinja Template

index.html uses Jinja to loop through notes and generate a grid layout.  Each note displays its title, content, labels, and a checklist.  Checklist items are conditionally styled based on their checked status in the database.  Form elements for adding notes, labels, and items are wired to JavaScript functions through onclick handlers.

### JavaScript and Asynchronous Updates

User interactions are handled by JavaScript using the fetch API.  When a note or iem is added, deleted, checked, or reordered, JavaScript sends a JSON payload to Flask and either updates the DOM or triggers a reload.  The toggleCheck function, for example, updates the database and instantly reflects changes visually with a strike-through effect.

### Drag-and-Drop with SortableJS

SortableJS enables drag-and-drop for both entire notes and checklist items.  The #notes container and all .checklist elements are sortable instances.  When the user clicks "Save Order," JavaScript builds arrays representing the new priorities and send them to the /update_order route.  This keeps the client and server in sync.

### Checklist Interactions

Each checklist item includes a checkbox tied to the /toggle_check route, styling for completed items, and a delete button that removes the item and refreshes the view.

### Labeling and Filtering

Each note can be tagged with multiple labels, stored in a labels table and linked through a note_labels junction table.  Clickinga label filters notes by the that tag.  A "Show All Notes" button resets the view.

### Database Schema

The SQLite database uses four tables: notes, checklist_items, labels, and note_labels.  Notes and checklist items include priority value, and checklist items also track checked status.  Queries use placeholders to prevent SQL injection.

### Full-Stack Integration

This project pushed me to go beyond the course material - especially with JavaScript's fetch API and real-time frontend/backend integration.  Although I scaled back from my original vision, I built a cohesive, interactive app from end to end, and learned a lot doing it.

## Acknowledgments

- SortableJS for drag-and-drop functionality
- ChatGPT for help structuring backend routes, data structure brainstorming and debugging JavaScript
- W3Schools for JavaScript and DOM references
- YouTube for concept walkthroughs on JavaScript, boolean logic, and async updates

## Final Thoughts

This was my first attempt at building a real web app from scratch.  It challenged me on multiple levels - from frontend/backend communication to asynchronous data handling.  It's not perfect, but........it works 🤣

