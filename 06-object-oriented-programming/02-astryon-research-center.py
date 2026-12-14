# ============================================
#   ASTRYON RESEARCH CENTER SYSTEM
# ============================================


# ============================================
#               RESEARCHER
# ============================================

class Researcher:

    def __init__(self, name, research_id, specialization):

        if not name.strip():
            raise ValueError("Researcher name cannot be empty.")

        if not research_id.strip():
            raise ValueError("Researcher ID cannot be empty.")

        if not specialization.strip():
            raise ValueError("Specialization cannot be empty.")

        self._name = name.strip()
        self._research_id = research_id.strip()
        self._specialization = specialization.strip()

    def display_info(self):
        print(f"Name: {self._name}")
        print(f"ID: {self._research_id}")
        print(f"Specialization: {self._specialization}")

    def introduce(self):
        print(
            f"Hello, I am {self._name}, "
            f"specialized in {self._specialization}."
        )

    @property
    def research_id(self):
        return self._research_id

    @property
    def name(self):
        return self._name


# ============================================
#               SCIENTIST
# ============================================

class Scientist(Researcher):

    def __init__(self, name, research_id, specialization, research_field):

        super().__init__(name, research_id, specialization)

        if not research_field.strip():
            raise ValueError("Research field cannot be empty.")

        self._research_field = research_field.strip()

    def display_info(self):
        super().display_info()
        print(f"Research Field: {self._research_field}")


# ============================================
#               ENGINEER
# ============================================

class Engineer(Researcher):

    def __init__(self, name, research_id, specialization, technical_area):

        super().__init__(name, research_id, specialization)

        if not technical_area.strip():
            raise ValueError("Technical area cannot be empty.")

        self._technical_area = technical_area.strip()

    def display_info(self):
        super().display_info()
        print(f"Technical Area: {self._technical_area}")


# ============================================
#             RESEARCH PROJECT
# ============================================

class ResearchProject:

    VALID_STATUS = ("Planning", "Active", "Completed", "Suspended")

    def __init__(self, title, project_id, leader):

        if not title.strip():
            raise ValueError("Project title cannot be empty.")

        if not project_id.strip():
            raise ValueError("Project ID cannot be empty.")

        if not isinstance(leader, Researcher):
            raise ValueError("A valid researcher must lead the project.")

        self._title = title.strip()
        self._project_id = project_id.strip()
        self._leader = leader
        self._status = "Planning"

        # The project leader automatically joins the team.
        self._researchers = [leader]

    @property
    def project_id(self):
        return self._project_id

    def add_researcher(self, researcher):

        if not isinstance(researcher, Researcher):
            raise ValueError("Invalid researcher.")

        if any(
            r.research_id == researcher.research_id
            for r in self._researchers
        ):
            raise ValueError("Researcher already added to project.")

        self._researchers.append(researcher)

    def remove_researcher(self, researcher):

        if not isinstance(researcher, Researcher):
            raise ValueError("Invalid researcher.")

        if researcher.research_id == self._leader.research_id:
            raise ValueError("The project leader cannot be removed.")

        if researcher not in self._researchers:
            raise ValueError("Researcher not found in project.")

        self._researchers.remove(researcher)

    def change_status(self, new_status):

        normalized_status = new_status.strip().lower()

        for status in self.VALID_STATUS:

            if normalized_status == status.lower():
                self._status = status
                return

        raise ValueError("Invalid project status.")

    def display_project(self):

        print("\n=== PROJECT INFO ===")
        print(f"Title: {self._title}")
        print(f"ID: {self._project_id}")
        print(f"Leader: {self._leader.name}")
        print(f"Status: {self._status}")

        print("Researchers:")

        for researcher in self._researchers:
            print(f"- {researcher.name}")


# ============================================
#              RESEARCH CENTER
# ============================================

class ResearchCenter:

    center_name = "ASTRYON RESEARCH CENTER"

    def __init__(self):

        self._researchers = []
        self._projects = []

    def register_researcher(self, researcher):

        if not isinstance(researcher, Researcher):
            raise ValueError("Invalid researcher.")

        if any(
            r.research_id == researcher.research_id
            for r in self._researchers
        ):
            raise ValueError("Duplicate Researcher ID.")

        self._researchers.append(researcher)

    def create_project(self, project):

        if not isinstance(project, ResearchProject):
            raise ValueError("Invalid research project.")

        if any(
            p.project_id == project.project_id
            for p in self._projects
        ):
            raise ValueError("Duplicate Project ID.")

        registered_leader = self.find_researcher(
            project._leader.research_id
        )

        if registered_leader is None:
            raise ValueError("Project leader is not registered.")

        self._projects.append(project)

    def find_researcher(self, research_id):

        research_id = research_id.strip()

        for researcher in self._researchers:

            if researcher.research_id == research_id:
                return researcher

        return None

    def find_project(self, project_id):

        project_id = project_id.strip()

        for project in self._projects:

            if project.project_id == project_id:
                return project

        return None

    def add_researcher_to_project(self, project_id, research_id):

        project = self.find_project(project_id)
        researcher = self.find_researcher(research_id)

        if project is None:
            raise ValueError("Project not found.")

        if researcher is None:
            raise ValueError("Researcher not found.")

        project.add_researcher(researcher)

    def remove_researcher_from_project(self, project_id, research_id):

        project = self.find_project(project_id)
        researcher = self.find_researcher(research_id)

        if project is None:
            raise ValueError("Project not found.")

        if researcher is None:
            raise ValueError("Researcher not found.")

        project.remove_researcher(researcher)

    def display_all_researchers(self):

        print("\n=== REGISTERED RESEARCHERS ===")

        if not self._researchers:
            print("No researchers registered.")
            return

        for researcher in self._researchers:
            researcher.display_info()
            print("----------------")

    def display_all_projects(self):

        print("\n=== PROJECTS ===")

        if not self._projects:
            print("No projects registered.")
            return

        for project in self._projects:
            project.display_project()
            print("----------------")

    def generate_report(self):

        print("\n=== SYSTEM REPORT ===")

        print(f"Research Center: {self.center_name}")
        print(f"Total Researchers: {len(self._researchers)}")
        print(f"Total Projects: {len(self._projects)}")

        status_counts = {
            status: 0
            for status in ResearchProject.VALID_STATUS
        }

        for project in self._projects:
            status_counts[project._status] += 1

        print("\n=== PROJECT STATUS SUMMARY ===")

        for status, total in status_counts.items():
            print(f"{status}: {total}")


# ============================================
#               INTERACTIVE MENU
# ============================================

def main():

    center = ResearchCenter()

    while True:

        print("\n=====================================")
        print("       ASTRYON RESEARCH CENTER")
        print("=====================================")

        print("1. Register Researcher")
        print("2. Create Research Project")
        print("3. Add Researcher to Project")
        print("4. Remove Researcher from Project")
        print("5. Display Researchers")
        print("6. Display Projects")
        print("7. Change Project Status")
        print("8. Generate System Report")
        print("0. Exit")

        option = input("\nSelect an option: ").strip()

        try:

            if option == "1":

                name = input("Name: ").strip()
                rid = input("Researcher ID: ").strip()
                specialization = input("Specialization: ").strip()

                role = input(
                    "Type (scientist/engineer): "
                ).strip().lower()

                if role == "scientist":

                    field = input("Research Field: ").strip()

                    researcher = Scientist(
                        name,
                        rid,
                        specialization,
                        field
                    )

                elif role == "engineer":

                    area = input("Technical Area: ").strip()

                    researcher = Engineer(
                        name,
                        rid,
                        specialization,
                        area
                    )

                else:
                    raise ValueError("Invalid researcher type.")

                center.register_researcher(researcher)

                print("Researcher registered successfully.")

            elif option == "2":

                title = input("Project Title: ").strip()
                pid = input("Project ID: ").strip()
                leader_id = input("Leader ID: ").strip()

                leader = center.find_researcher(leader_id)

                if leader is None:
                    raise ValueError(
                        "Leader must be a registered researcher."
                    )

                project = ResearchProject(title, pid, leader)

                center.create_project(project)

                print("Project created successfully.")

            elif option == "3":

                pid = input("Project ID: ").strip()
                rid = input("Researcher ID: ").strip()

                center.add_researcher_to_project(pid, rid)

                print("Researcher added to project.")

            elif option == "4":

                pid = input("Project ID: ").strip()
                rid = input("Researcher ID: ").strip()

                center.remove_researcher_from_project(pid, rid)

                print("Researcher removed from project.")

            elif option == "5":

                center.display_all_researchers()

            elif option == "6":

                center.display_all_projects()

            elif option == "7":

                pid = input("Project ID: ").strip()
                new_status = input("New Status: ").strip()

                project = center.find_project(pid)

                if project is None:
                    raise ValueError("Project not found.")

                project.change_status(new_status)

                print("Status updated successfully.")

            elif option == "8":

                center.generate_report()

            elif option == "0":

                print("Exiting system...")
                break

            else:

                print("Invalid option.")

        except ValueError as error:

            print(f"Error: {error}")


if __name__ == "__main__":
    main()
