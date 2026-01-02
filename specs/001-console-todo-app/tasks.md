---

description: "Task list for Console Todo Application"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan in root directory
- [ ] T002 Initialize Python project with requirements.txt (empty file for no dependencies)
- [ ] T003 [P] Create __init__.py files in src/, src/models/, src/services/, src/ui/, tests/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Create Task model in src/models/task.py with id, title, description, status fields
- [ ] T005 Create TodoService class in src/services/todo_service.py with in-memory storage
- [ ] T006 Create CLI Interface in src/cli/main.py with interactive menu
- [ ] T007 Create main application entry point in src/main.py
- [ ] T008 Create requirements.txt as empty file to document no external dependencies

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a required title and optional description

**Independent Test**: Can be fully tested by adding tasks with various titles and descriptions and verifying they appear in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for Task model creation in tests/test_task.py
- [ ] T010 [P] [US1] Contract test for add task functionality in tests/test_task_service.py

### Implementation for User Story 1

- [ ] T011 [P] [US1] Implement Task model with @dataclass decorator in src/models/task.py
- [ ] T012 [P] [US1] Add Task model fields: id: int, title: str, description: str = "", completed: bool = False in src/models/task.py
- [ ] T013 [US1] Implement Task model __str__ method returning formatted string with status emoji in src/models/task.py
- [ ] T014 [US1] Implement add_task method in TaskService in src/services/task_service.py
- [ ] T015 [US1] Implement input validation for task title in src/services/task_service.py
- [ ] T016 [US1] Implement auto-ID generation in src/services/task_service.py
- [ ] T017 [US1] Implement add task menu option in src/ui/menu.py
- [ ] T018 [US1] Connect add task functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to view all their tasks with ID, title, description, and status (✅/⏳)

**Independent Test**: Can be fully tested by adding tasks and then viewing the list to verify all tasks are displayed correctly with their ID, title, description, and status.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Contract test for view task list functionality in tests/test_task_service.py
- [ ] T020 [P] [US2] Integration test for viewing task list in tests/test_task_service.py

### Implementation for User Story 2

- [ ] T021 [P] [US2] Implement get_all_tasks method in TaskService in src/services/task_service.py
- [ ] T022 [US2] Implement get_task_by_id method in TaskService in src/services/task_service.py
- [ ] T023 [US2] Implement view task list menu option in src/ui/menu.py
- [ ] T024 [US2] Format task display with emojis (✅/⏳) in src/ui/menu.py
- [ ] T025 [US2] Handle empty task list case in src/ui/menu.py
- [ ] T026 [US2] Connect view task list functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P2)

**Goal**: Enable users to mark tasks as complete/incomplete to track their progress

**Independent Test**: Can be fully tested by marking tasks as complete and verifying their status changes from pending (⏳) to complete (✅).

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US3] Contract test for mark task complete functionality in tests/test_task_service.py
- [ ] T028 [P] [US3] Integration test for mark task complete in tests/test_task_service.py

### Implementation for User Story 3

- [ ] T029 [P] [US3] Implement toggle_task_status method in TaskService in src/services/task_service.py
- [ ] T030 [US3] Implement mark task complete menu option in src/ui/menu.py
- [ ] T031 [US3] Handle invalid task ID for marking complete in src/ui/menu.py
- [ ] T032 [US3] Connect mark task complete functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task (Priority: P3)

**Goal**: Enable users to update task title and/or description by providing the task ID

**Independent Test**: Can be fully tested by updating tasks and verifying the changes are reflected in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US4] Contract test for update task functionality in tests/test_task_service.py
- [ ] T034 [P] [US4] Integration test for update task in tests/test_task_service.py

### Implementation for User Story 4

- [ ] T035 [P] [US4] Implement update_task method in TaskService in src/services/task_service.py
- [ ] T036 [US4] Implement update task menu option in src/ui/menu.py
- [ ] T037 [US4] Handle invalid task ID for updating in src/ui/menu.py
- [ ] T038 [US4] Connect update task functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to delete tasks by providing the task ID

**Independent Test**: Can be fully tested by deleting tasks and verifying they no longer appear in the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T039 [P] [US5] Contract test for delete task functionality in tests/test_task_service.py
- [ ] T040 [P] [US5] Integration test for delete task in tests/test_task_service.py

### Implementation for User Story 5

- [ ] T041 [P] [US5] Implement delete_task method in TaskService in src/services/task_service.py
- [ ] T042 [US5] Implement delete task menu option in src/ui/menu.py
- [ ] T043 [US5] Handle invalid task ID for deletion in src/ui/menu.py
- [ ] T044 [US5] Connect delete task functionality to main application flow in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T045 [P] Add error handling with clear messages across all modules
- [ ] T046 [P] Add docstrings to all functions and classes
- [ ] T047 [P] Add type hints to all functions
- [ ] T048 [P] Create README.md with project documentation
- [ ] T049 [P] Add input validation for all user inputs
- [ ] T050 [P] Add unit tests for all critical functionality in tests/
- [ ] T051 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before UI/menu
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "T009 [P] [US1] Unit test for Task model creation in tests/test_task.py"
Task: "T010 [P] [US1] Contract test for add task functionality in tests/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "T011 [P] [US1] Implement Task model with @dataclass decorator in src/models/task.py"
Task: "T012 [P] [US1] Add Task model fields: id: int, title: str, description: str = "", completed: bool = False in src/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence