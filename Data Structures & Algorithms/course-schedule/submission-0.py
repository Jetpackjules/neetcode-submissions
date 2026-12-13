class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # EDGE1: IMPOSSIBLE IF NO COURSES HAVENO PREREQES
        # 2) if any do, work backawrds?

        # O(N^2) is sol 1
        courses = {}
        prereqs = {}
        for course, req in prerequisites:
            courses.setdefault(course, set()).add(req)
            prereqs.setdefault(req, []).append(course)
            
        # check for empty courses

        remaining = numCourses


        complete = []
        for course in range(numCourses):
            if course not in courses:
                complete.append(course)
                remaining -= 1
        
        # loop while there are new courses available and not all done:
        while complete:
            # print("CURR COMP:", complete)
            course = complete.pop()
            if course not in prereqs:
                continue

            # print(complete, course, prereqs[course])
            for parent in prereqs[course]:
                # print(courses[parent])
                courses[parent].remove(course)
                # Checking if course is not takeable:
                if not courses[parent]:
                    remaining -= 1
                    complete.append(parent)

                # for toUpdate in prereqs[course]:
                #     course[toUpdate].remove()

        print(remaining)
        if remaining:
            return False
        return True


        