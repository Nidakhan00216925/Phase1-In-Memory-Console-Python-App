# Actionable Tasks: In-Memory Python Console Todo Application (Phase I)

**Branch**: `001-in-memory-todo-app` | **Date**: 2026-01-02 | **Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

## Implementation Strategy

The implementation will follow an incremental and iterative approach, prioritizing core user stories first. Each phase is designed to deliver a testable increment of functionality.

*   **MVP Scope**: User Story 1 (Add and View Tasks) will constitute the Minimum Viable Product, enabling users to add new tasks and see them in a list.
*   **Incremental Delivery**: Subsequent user stories will be implemented in priority order (P2, P3), building upon the foundational components.
*   **Clean Code Principles**: Adherence to Python best practices, clear separation of concerns, and readable code will be maintained throughout.

## Phase 1: Setup & Project Initialization

*(Goal: Establish the basic project structure and environment.)*

- [ ] T001 Create root `src/` directory for application source code.
- [ ] T002 Create `src/domain/` directory for domain entities.
- [ ] T003 Create `src/services/` directory for application services.
- [ ] T004 Create `src/cli/` directory for the command-line interface.
- [ ] T005 Create `src/main.py` as the main application entry point.
- [ ] T006 Create `pyproject.toml` for project metadata and UV/poetry setup.
- [ ] T007 Initialize a `uv` virtual environment and install project dependencies (if any beyond standard library).

## Phase 2: Foundational Components

*(Goal: Implement core domain entity and the service managing the in-memory state. This phase is a prerequisite for all user stories.)*

- [ ] T008 Create a `Task` class in `src/domain/task.py` with `id`, `description`, and `status` attributes.
- [ ] T009 Implement `__init__`, `__eq__`, `__hash__`, and `__repr__` methods for `Task` class in `src/domain/task.py`.
- [ ] T010 Create a `TodoService` class in `src/services/todo_service.py` to manage an in-memory collection of `Task` objects.
- [ ] T011 Implement an internal mechanism in `TodoService` for assigning unique, sequential IDs to new tasks.

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1)

*(Goal: Enable users to add new tasks and view all existing tasks. This is the MVP.)*

- [ ] T012 [US1] Implement `add_task(description: str) -> Task` method in `src/services/todo_service.py` to create and store a new task.
- [ ] T013 [US1] Implement `list_tasks() -> List[Task]` method in `src/services/todo_service.py` to return all stored tasks.
- [ ] T014 [US1] Create command-line argument parsing for the "add" command in `src/cli/commands.py` (or integrated into `main.py`).
- [ ] T015 [US1] Create command-line argument parsing for the "list" command in `src/cli/commands.py` (or integrated into `main.py`).
- [ ] T016 [US1] Integrate "add" command with `TodoService` in `src/main.py` to handle task creation.
- [ ] T017 [US1] Integrate "list" command with `TodoService` in `src/main.py` to display tasks to the console.
- [ ] T018 [US1] Implement console output formatting for displaying tasks and confirmation messages in `src/cli/display.py` (or integrated into `main.py`).
- [ ] T019 [US1] Handle edge case: empty or whitespace-only description for new tasks.

## Phase 4: User Story 2 - Update a Task (Priority: P2)

*(Goal: Enable users to modify the description of an existing task.)*

- [ ] T020 [US2] Implement `update_task(task_id: int, new_description: str) -> Optional[Task]` method in `src/services/todo_service.py` to update a task's description.
- [ ] T021 [US2] Create command-line argument parsing for the "update" command in `src/cli/commands.py`.
- [ ] T022 [US2] Integrate "update" command with `TodoService` in `src/main.py` to handle task modification.
- [ ] T023 [US2] Implement console output for update confirmation/error in `src/cli/display.py`.
- [ ] T024 [US2] Handle edge case: updating a non-existent task ID.
- [ ] T025 [US2] Handle edge case: empty or whitespace-only new description for update.

## Phase 5: User Story 3 - Mark a Task as Complete (Priority: P2)

*(Goal: Enable users to change the status of a task to complete.)*

- [ ] T026 [US3] Implement `mark_complete(task_id: int) -> Optional[Task]` method in `src/services/todo_service.py`.
- [ ] T027 [US3] Create command-line argument parsing for the "complete" command in `src/cli/commands.py`.
- [ ] T028 [US3] Integrate "complete" command with `TodoService` in `src/main.py` to handle status change.
- [ ] T029 [US3] Implement console output for completion confirmation/error in `src/cli/display.py`.
- [ ] T030 [US3] Handle edge case: marking a non-existent task ID as complete.

## Phase 6: User Story 4 - Delete a Task (Priority: P3)

*(Goal: Enable users to remove tasks from the list.)*

- [ ] T031 [US4] Implement `delete_task(task_id: int) -> bool` method in `src/services/todo_service.py` to remove a task.
- [ ] T032 [US4] Create command-line argument parsing for the "delete" command in `src/cli/commands.py`.
- [ ] T033 [US4] Integrate "delete" command with `TodoService` in `src/main.py` to handle task removal.
- [ ] T034 [US4] Implement console output for deletion confirmation/error in `src/cli/display.py`.
- [ ] T035 [US4] Handle edge case: deleting a non-existent task ID.

## Phase 7: Polish & Cross-Cutting Concerns

*(Goal: Improve user experience, robustness, and ensure all non-functional requirements are met.)*

- [ ] T036 Implement a central `main` function in `src/main.py` to handle overall command dispatching.
- [ ] T037 Implement a global error handling mechanism for unhandled exceptions in `src/main.py`.
- [ ] T038 Refine console output messages for clarity and consistency across all commands.
- [ ] T039 Ensure `pyproject.toml` includes script entry points for easy execution (e.g., `todo` command).
- [ ] T040 Review and refine `quickstart.md` with final command examples.

## Dependency Graph

The phases are designed to be largely sequential, with foundational components blocking user stories. Within user story phases, tasks are generally sequential but some can be parallelized (marked with `[P]`).

*   **Phase 1** (Setup) → **Phase 2** (Foundational)
*   **Phase 2** → **Phase 3** (US1)
*   **Phase 3** → **Phase 4** (US2)
*   **Phase 3** → **Phase 5** (US3) *(US2 and US3 can potentially be developed in parallel after US1, but both depend on foundational components and US1's basic structure)*
*   **Phase 4 & 5** → **Phase 6** (US4)
*   **Phase 3, 4, 5, 6** → **Phase 7** (Polish)

## Parallel Execution Opportunities

*   **Phase 1 (Setup)**: Tasks are generally sequential.
*   **Phase 2 (Foundational)**: Tasks are generally sequential.
*   **Phase 3 (US1)**:
    *   T012 and T013 (`TodoService` methods) can be developed in parallel with T014, T015, T016, T017 (CLI integration) after the `Task` class is defined.
*   **Phase 4 (US2)** and **Phase 5 (US3)**:
    *   Once User Story 1 (Add and View) is complete and stable, User Story 2 (Update) and User Story 3 (Mark Complete) can be developed in parallel as their core logic and CLI interactions are largely independent beyond needing existing tasks.
*   **Phase 6 (US4)**: After foundational and initial user stories are complete.
*   **Phase 7 (Polish)**: Many polish tasks can be done in parallel once core functionality is stable.

## Independent Test Criteria per User Story

*   **User Story 1 - Add and View Tasks (P1)**:
    *   Can run `python src/main.py add "Task description"`.
    *   Can run `python src/main.py list` and see the added task(s) with correct ID and incomplete status.
    *   Can run `python src/main.py list` when no tasks exist and see an empty list message.
    *   Attempting to add an empty task results in an error message.
*   **User Story 2 - Update a Task (P2)**:
    *   Can add a task, then run `python src/main.py update <ID> "New description"` and verify the update via `list`.
    *   Attempting to update a non-existent task ID results in an error message.
    *   Attempting to update with an empty description results in an error message.
*   **User Story 3 - Mark a Task as Complete (P2)**:
    *   Can add an incomplete task, then run `python src/main.py complete <ID>` and verify its status as complete via `list` (e.g., `[x] Task ID: 1, Description: ...`).
    *   Attempting to complete a non-existent task ID results in an error message.
*   **User Story 4 - Delete a Task (P3)**:
    *   Can add a task, then run `python src/main.py delete <ID>` and verify its absence via `list`.
    *   Attempting to delete a non-existent task ID results in an error message.
