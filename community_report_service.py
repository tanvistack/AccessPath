
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "database" / "accesspath.db"


class CommunityReportService:

    def submit_report(self, name, location, report_type, description):

        conn = sqlite3.connect(DATABASE_PATH)

        try:
            cursor = conn.cursor()

            # Check whether the location already exists
            cursor.execute("""
                SELECT location_id
                FROM Locations
                WHERE LOWER(TRIM(name)) = LOWER(TRIM(?))
                LIMIT 1
            """, (location,))

            existing_location = cursor.fetchone()

            if existing_location:
                location_id = existing_location[0]

            else:
                # Create a new location
                # Coordinates are placeholders until geocoding is added
                cursor.execute("""
                    INSERT INTO Locations
                    (name, latitude, longitude, location_type)
                    VALUES (?, 0, 0, ?)
                """, (location, "Community Report - Coordinates Pending"))

                location_id = cursor.lastrowid

            # Save the community report
            cursor.execute("""
                INSERT INTO CommunityReports
                (location_id, report_type, description, status)
                VALUES (?, ?, ?, 'pending')
            """, (location_id, report_type, description))

            conn.commit()

            return {
                "success": True,
                "message": "Your accessibility report has been submitted successfully!"
            }

        except sqlite3.Error as error:
            conn.rollback()

            return {
                "success": False,
                "message": str(error)
            }

        finally:
            conn.close()

