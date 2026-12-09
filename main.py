# Simple Task and Productivity Tracker
import pandas as pd
import matplotlib.pyplot as plt

# All tasks are kept in this list while the program runs.
# Each task is a list: [id, task, category, priority, status]
tasks = []


# ---------- Read the file ----------
def load_tasks():
    try:
        file = open("tasks.csv", "r")
        lines = file.readlines()
        file.close()
        for line in lines[1:]:          # lines[0] is the heading, so skip it
            if line.strip() != "":
                tasks.append(line.strip().split(","))
    except FileNotFoundError:
        print("No tasks.csv file found. Starting with an empty list.")


# ---------- Write the file ----------
def save_tasks():
    file = open("tasks.csv", "w")
    file.write("id,task,category,priority,status\n")
    for t in tasks:
        file.write(",".join(t) + "\n")
    file.close()


# ---------- 1. Add a task ----------
def add_task():
    name = input("Enter task name: ").strip()
    if name == "":
        print("Error: task name cannot be empty.")
        return
    name = name.replace(",", " ")       # commas would break the CSV file

    category = input("Category (Study/Personal/Health/Work): ").strip().capitalize()
    if category != "Study" and category != "Personal" and category != "Health" and category != "Work":
        print("Error: category must be Study, Personal, Health or Work.")
        return

    priority = input("Priority (High/Medium/Low): ").strip().capitalize()
    if priority != "High" and priority != "Medium" and priority != "Low":
        print("Error: priority must be High, Medium or Low.")
        return

    # new id = biggest id + 1
    biggest = 0
    for t in tasks:
        if int(t[0]) > biggest:
            biggest = int(t[0])
    new_id = biggest + 1

    tasks.append([str(new_id), name, category, priority, "Pending"])
    save_tasks()
    print("Task added with id", new_id)


# ---------- 2. Show all tasks ----------
def show_tasks():
    if len(tasks) == 0:
        print("No tasks found.")
        return
    print("ID | Task | Category | Priority | Status")
    for t in tasks:
        print(t[0], "|", t[1], "|", t[2], "|", t[3], "|", t[4])


# ---------- 3. Mark a task as done ----------
def update_task():
    try:
        task_id = int(input("Enter task id to mark as Done: "))
    except ValueError:
        print("Error: id must be a number.")
        return

    for t in tasks:
        if t[0] == str(task_id):
            t[4] = "Done"
            save_tasks()
            print("Task marked as Done.")
            return
    print("Error: no task with that id.")


# ---------- 4. Delete a task ----------
def delete_task():
    try:
        task_id = int(input("Enter task id to delete: "))
    except ValueError:
        print("Error: id must be a number.")
        return

    for t in tasks:
        if t[0] == str(task_id):
            tasks.remove(t)
            save_tasks()
            print("Task deleted.")
            return
    print("Error: no task with that id.")


# ---------- 5. Search a task ----------
def search_task():
    word = input("Enter a word to search: ").strip().lower()
    if word == "":
        print("Error: search word cannot be empty.")
        return

    found = False
    for t in tasks:
        if word in t[1].lower():
            print(t[0], "|", t[1], "|", t[2], "|", t[3], "|", t[4])
            found = True
    if found == False:
        print("No matching tasks found.")


# ---------- 6. Analysis and charts (Pandas) ----------
def analyse():
    if len(tasks) == 0:
        print("No tasks to analyse.")
        return

    df = pd.read_csv("tasks.csv")       # read the file into a Pandas table

    total = len(df)
    done = len(df[df["status"] == "Done"])
    pending = total - done
    percent = round(done / total * 100, 1)

    print("Total tasks     :", total)
    print("Completed tasks :", done)
    print("Pending tasks   :", pending)
    print("Completion rate :", percent, "%")
    print("")
    print("Tasks in each category:")
    print(df["category"].value_counts().to_string())
    print("")
    print("Completed tasks in each category:")
    print(df[df["status"] == "Done"]["category"].value_counts().to_string())

    # Chart 1: tasks in each category
    counts = df["category"].value_counts()
    counts.plot(kind="bar", color="steelblue")
    plt.yticks(range(0, counts.max() + 2))
    plt.title("Tasks in Each Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("chart1_category.png")
    plt.close()

    # Chart 2: done vs pending
    plt.pie([done, pending], labels=["Done", "Pending"], autopct="%1.1f%%")
    plt.title("Completed vs Pending Tasks")
    plt.savefig("chart2_status.png")
    plt.close()

    print("")
    print("Charts saved: chart1_category.png and chart2_status.png")


# ---------- Menu ----------
def main():
    load_tasks()
    while True:
        print("")
        print("===== TASK TRACKER =====")
        print("1. Add task")
        print("2. Show all tasks")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Search task")
        print("6. Analysis and charts")
        print("7. Exit")
        choice = input("Enter choice (1-7): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            search_task()
        elif choice == "6":
            analyse()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 7.")


main()
