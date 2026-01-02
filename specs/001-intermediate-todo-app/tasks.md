---

description: "Task list for Intermediate Console Todo Application"
---

# Tasks: Intermediate Console Todo Application

**Input**: Design documents from `/specs/001-intermediate-todo-app/`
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
- [ ] T002 Initialize Python project with requirements.txt (including rich library)
- [ ] T003 [P] Create __init__.py files in src/, src/models/, src/services/, src/ui/, tests/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Extend Task model in src/models/task.py with priority and tags fields
- [ ] T005 Create Enhanced TodoService in src/services/todo_service.py with search/filter/sort
- [ ] T006 Create Premium Console Interface in src/cli/main.py with rich formatting
- [ ] T007 Create main application entry point in src/main.py
- [ ] T008 Update requirements.txt to include rich library dependency

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Set Task Priority (Priority: P1) 🎯 MVP

**Goal**: Enable users to assign priorities to their tasks so that they can focus on what's most important

**Independent Test**: Can be fully tested by setting priorities on tasks and verifying they display with appropriate indicators (🔥, ⚡, 🌙).

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for priority setting functionality in tests/test_task.py
- [ ] T010 [P] [US1] Contract test for set priority functionality in tests/test_todo_service.py

### Implementation for User Story 1

- [ ] T011 [P] [US1] Extend Task model with priority field: str = "medium" in src/models/task.py
- [ ] T012 [US1] Implement priority validation in Task model in src/models/task.py
- [ ] T013 [US1] Update Task model __str__ method for priority display with emojis in src/models/task.py
- [ ] T014 [US1] Implement set_priority method in TodoService in src/services/todo_service.py
- [ ] T015 [US1] Implement priority mapping (high → 🔥, medium → ⚡, low → 🌙) in src/services/todo_service.py
- [ ] T016 [US1] Implement set priority menu option in src/cli/main.py
- [ ] T017 [US1] Connect set priority functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Manage Task Tags (Priority: P1)

**Goal**: Enable users to add and remove tags from their tasks so that they can categorize and organize them effectively

**Independent Test**: Can be fully tested by adding/removing tags on tasks and verifying they display as colored badges.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T018 [P] [US2] Contract test for manage tags functionality in tests/test_todo_service.py
- [ ] T019 [P] [US2] Integration test for manage tags in tests/test_todo_service.py

### Implementation for User Story 2

- [ ] T020 [P] [US2] Extend Task model with tags field: list[str] = field(default_factory=list) in src/models/task.py
- [ ] T021 [US2] Update Task model __str__ method for tags display as [tag1][tag2] in src/models/task.py
- [ ] T022 [US2] Implement manage_tags method in TodoService in src/services/todo_service.py
- [ ] T023 [US2] Implement add_tag and remove_tag methods in TodoService in src/services/todo_service.py
- [ ] T024 [US2] Implement manage tags menu option in src/cli/main.py
- [ ] T025 [US2] Connect manage tags functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search Tasks (Priority: P2)

**Goal**: Enable users to search their tasks by keyword so that they can quickly find specific items in their list

**Independent Test**: Can be fully tested by searching for keywords and verifying relevant tasks are returned.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US3] Contract test for search tasks functionality in tests/test_todo_service.py
- [ ] T027 [P] [US3] Integration test for search tasks in tests/test_todo_service.py

### Implementation for User Story 3

- [ ] T028 [P] [US3] Implement search_tasks method in TodoService in src/services/todo_service.py
- [ ] T029 [US3] Implement keyword search across title and description in src/services/todo_service.py
- [ ] T030 [US3] Implement search tasks menu option in src/cli/main.py
- [ ] T031 [US3] Handle search results display in src/cli/main.py
- [ ] T032 [US3] Connect search tasks functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Filter Tasks (Priority: P2)

**Goal**: Enable users to filter their tasks by status, priority, or tag so that they can focus on specific subsets of their tasks

**Independent Test**: Can be fully tested by applying filters and verifying only matching tasks are displayed.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US4] Contract test for filter tasks functionality in tests/test_todo_service.py
- [ ] T034 [P] [US4] Integration test for filter tasks in tests/test_todo_service.py

### Implementation for User Story 4

- [ ] T035 [P] [US4] Implement filter_tasks method in TodoService in src/services/todo_service.py
- [ ] T036 [US4] Implement filter by status, priority, and tag in src/services/todo_service.py
- [ ] T037 [US4] Implement filter tasks menu option in src/cli/main.py
- [ ] T038 [US4] Handle filter results display in src/cli/main.py
- [ ] T039 [US4] Connect filter tasks functionality to main application flow in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Sort Tasks (Priority: P3)

**Goal**: Enable users to sort their tasks by different criteria so that they can organize them in a way that makes sense for their workflow

**Independent Test**: Can be fully tested by applying different sort options and verifying tasks are displayed in the correct order.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T040 [P] [US5] Contract test for sort tasks functionality in tests/test_todo_service.py
- [ ] T041 [P] [US5] Integration test for sort tasks in tests/test_todo_service.py

### Implementation for User Story 5

- [ ] T042 [P] [US5] Implement sort_tasks method in TodoService in src/services/todo_service.py
- [ ] T043 [US5] Implement sort by priority, alphabetically, and creation time in src/services/todo_service.py
- [ ] T044 [US5] Implement sort tasks menu option in src/cli/main.py
- [ ] T045 [US5] Handle sorted results display in src/cli/main.py
- [ ] T046 [US5] Connect sort tasks functionality to main application flow in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T047 [P] Enhance task display with rich library formatting
- [ ] T048 [P] Add stunning visual output with colors and emojis using rich
- [ ] T049 [P] Create enhanced table format for task display using rich
- [ ] T050 [P] Add docstrings to all functions and classes
- [ ] T051 [P] Add type hints to all functions
- [ ] T052 [P] Create README.md with rich setup and run instructions
- [ ] T053 [P] Add unit tests for all enhanced functionality in tests/
- [ ] T054 Run quickstart.md validation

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
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before UI/cli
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
Task: "T009 [P] [US1] Unit test for priority setting functionality in tests/test_task.py"
Task: "T010 [P] [US1] Contract test for set priority functionality in tests/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "T011 [P] [US1] Extend Task model with priority field: str = "medium" in src/models/task.py"
Task: "T012 [US1] Implement priority validation in Task model in src/models/task.py"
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