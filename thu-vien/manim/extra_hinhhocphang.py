import numpy as np
from manim import *
import math

# Cài đặt viết tiếng Việt trong Latex
tex_template = TexTemplate()
tex_template.add_to_preamble(
    r"""
\usepackage[utf8]{vietnam}
\usepackage[left=2cm,right=1cm,top=1cm,bottom=1cm]{geometry}
"""
)
Tex.set_default(tex_template=tex_template)
MathTex.set_default(tex_template=tex_template)

# -------------------------------------------------------------------------------------


# Hàm tìm giao điểm của hai đường thẳng
def get_lines_intersection(line_1: Line, line_2: Line) -> np.array:
    """
    Returns the intersection point of two lines in 2D space.

    Parameters:
    - line_1: A Manim `Line` object representing the first line.
    - line_2: A Manim `Line` object representing the second line.

    Returns:
    - A NumPy array representing the coordinates [x, y, z] of the intersection point,
      if the lines intersect.
    - If the lines are parallel and do not intersect, it may return a result based
      on the behavior of the `line_intersection` method in Manim.

    Notes:
    - This function assumes the lines exist in 2D space (i.e., z = 0).
    - The function only works with `Line` objects and uses their start and end points
      for calculations.
    """
    return line_intersection(line_1.get_start_and_end(), line_2.get_start_and_end())


# Hàm tìm điểm chia đoạn thẳng theo tỉ số
def get_divided_point(
    first_point: np.array, second_point: np.array, ratio: float
) -> np.array:
    """
    Returns the point (as a numpy array) that divides the line segment between
    first_point and second_point in the given ratio.

    The formula for finding the point P dividing AB in ratio m:n is:
    P = (n * A + m * B) / (m + n)
    Here, ratio = m/(m + n), so we can rewrite as:
    P = (1 - ratio) * A + ratio * B

    Parameters:
    - first_point: A numpy array (x, y, z) representing the first point (e.g., point A).
    - second_point: A numpy array (x, y, z) representing the second point (e.g., point B).
    - ratio: A scalar value (positive or negative) that defines the ratio of division.

    Returns:s
    - A numpy array representing the computed point.
    """
    # Calculate the divided point based on the given ratio
    divided_point = (1 - ratio) * np.array(first_point) + ratio * np.array(second_point)
    return divided_point


# Hàm vẽ đường thẳng đi qua một điểm và song song với một đường thẳng cho trước
def get_parallel_line(point: np.array, line: Line, direction=0, length=5) -> Line:
    """
    Returns a new line that passes through the given point and is parallel to the given line.

    Parameters:
    - point: A numpy array (x, y, z) representing the point through which the parallel line will pass.
    - line: A Manim Line object that the new line will be parallel to.
    - length: The length of the new parallel line (default is 5 units).
    - direction : Chọn hướng kéo dài của đoạn thẳng. Chọn 0 kéo dài hai phía, chọn 1 kéo dài cùng chiều với đoạn thẳng, chọn -1 kéo dài phía ngược chiều với đoạn thẳng
    Returns:
    - A new Line object that is parallel to the original line and passes through the given point.
    """
    # Get the direction vector of the original line
    direction_vector = line.get_unit_vector()
    # Create a new line that starts and ends around the point with the same direction
    if direction == 0:
        start_point = np.array(point) - (direction_vector * length / 2)
        end_point = np.array(point) + (direction_vector * length / 2)
    elif direction == 1:
        start_point = np.array(point)
        end_point = np.array(point) + direction_vector * length
    elif direction == -1:
        start_point = np.array(point)
        end_point = np.array(point) - direction_vector * length
    else:
        raise ValueError("Invalid direction. Choose between '-1', '0', or '1'")
    # Return the parallel line
    return Line(start_point, end_point)


# Hàm vẽ đường thẳng đi qua một điểm và vuông góc với một đường thẳng cho trước
def get_perpendicular_line(point: np.array, line: Line, length=5) -> Line:
    """
    Returns a new line that passes through the given point and is perpendicular to the given line.

    Parameters:
    - point: A numpy array (x, y, z) representing the point through which the perpendicular line will pass.
    - line: A Manim Line object that the new line will be perpendicular to.
    - length: The length of the new perpendicular line (default is 5 units).

    Returns:
    - A new Line object that is perpendicular to the original line and passes through the given point.
    """
    # Get the direction vector of the original line
    direction_vector = line.get_unit_vector()

    # Calculate the perpendicular direction vector (swap and negate x and y components)
    perpendicular_vector = np.array([-direction_vector[1], direction_vector[0], 0])

    # Create the new line that starts and ends around the point, in the perpendicular direction
    start_point = np.array(point) - (perpendicular_vector * length / 2)
    end_point = np.array(point) + (perpendicular_vector * length / 2)

    # Return the perpendicular line
    return Line(start_point, end_point)


# Hàm tìm hình chiếu vuông góc của một điểm trên một đường thẳng cho trước
def get_projection_on_line(point: np.array, line: Line) -> np.array:
    """
    Returns the projection of a point onto a given line.

    Parameters:
    - point: A numpy array (x, y, z) representing the point to be projected.
    - line: A Manim Line object that serves as the projection line.

    Returns:
    - A numpy array representing the projected point on the line.
    """
    # Get the direction vector of the line
    direction_vector = line.get_unit_vector()

    # Get the starting point of the line
    line_start = line.get_start()

    # Compute the vector from the line start to the point
    point_vector = np.array(point) - np.array(line_start)

    # Project the point onto the line (dot product)
    projection_length = np.dot(point_vector, direction_vector)
    projection = line_start + projection_length * direction_vector

    return projection


# Hàm tìm điểm đối xứng của một điểm qua một đường thẳng cho trước
def reflect_point_about_line(point: np.array, line: Line) -> np.array:
    """
    Returns the reflection of a point about a given line.

    Parameters:
    - point: A numpy array (x, y, z) representing the point to be reflected.
    - line: A Manim Line object that serves as the reflection line.

    Returns:
    - A numpy array representing the reflected point.
    """
    # Get the projection of the point onto the line
    projection = get_projection_on_line(point, line)

    # Reflection formula: 2 * Projection - Point
    reflected_point = 2 * projection - point

    return reflected_point


# Hàm tìm trọng tâm của tam giác
def get_centroid(point_A: np.array, point_B: np.array, point_C: np.array) -> np.array:
    """
    Calculate the centroid of a triangle given its points A, B, and C.
    """
    # Extract x and y coordinates from the points
    Ax, Ay = point_A[0], point_A[1]
    Bx, By = point_B[0], point_B[1]
    Cx, Cy = point_C[0], point_C[1]

    # Calculate the centroid coordinates (average of the points' coordinates)
    x_centroid = (Ax + Bx + Cx) / 3
    y_centroid = (Ay + By + Cy) / 3

    # Return the centroid as a NumPy array with z = 0 for 2D
    return np.array([x_centroid, y_centroid, 0])


def get_projection_point(vertex, opposite_line, orthocenter):
    """
    Calculate the projection of a vertex onto the opposite side of the triangle.
    This finds the foot of the perpendicular from the vertex onto the opposite side.
    """
    # (sửa 2026-12-10: trước gọi get_intersection_between_lines không tồn tại → NameError;
    #  chiếu thẳng đỉnh lên cạnh, đúng cả khi đỉnh trùng trực tâm — tam giác vuông)
    return get_projection_on_line(vertex, opposite_line)


# Hàm tìm chân đường cao trong tam giác
def get_altitude_foot_points(
    vertex_A: np.array, vertex_B: np.array, vertex_C: np.array
) -> list:
    """
    Calculate the points where the altitudes of a triangle intersect the opposite sides.
    These are the foot of the perpendicular from each vertex to the opposite side.

    Returns a list of three points: [foot_A, foot_B, foot_C].
    """
    # Calculate the orthocenter of the triangle
    orthocenter = get_orthocenter(vertex_A, vertex_B, vertex_C)

    # Project each vertex onto the opposite side
    projection_A_on_BC = get_projection_point(
        vertex_A, Line(vertex_B, vertex_C), orthocenter
    )
    projection_B_on_CA = get_projection_point(
        vertex_B, Line(vertex_A, vertex_C), orthocenter
    )
    projection_C_on_AB = get_projection_point(
        vertex_C, Line(vertex_A, vertex_B), orthocenter
    )

    # Return the projection points as a list
    return [projection_A_on_BC, projection_B_on_CA, projection_C_on_AB]


# Hàm tìm trực tâm của tam giác
def get_orthocenter(
    point_A: np.array, point_B: np.array, point_C: np.array
) -> np.array:
    """
    Calculate the orthocenter of a triangle given its points A, B, and C.
    """
    # Calculate the lengths of the sides opposite to each vertex
    side_a_length = Line(point_B, point_C).get_length()  # Side opposite to vertex A
    side_b_length = Line(point_C, point_A).get_length()  # Side opposite to vertex B
    side_c_length = Line(point_A, point_B).get_length()  # Side opposite to vertex C

    # Calculate the angles at each vertex using the law of cosines
    angle_A = math.acos(
        (side_b_length**2 + side_c_length**2 - side_a_length**2)
        / (2 * side_b_length * side_c_length)
    )
    angle_B = math.acos(
        (side_a_length**2 + side_c_length**2 - side_b_length**2)
        / (2 * side_a_length * side_c_length)
    )
    angle_C = math.acos(
        (side_a_length**2 + side_b_length**2 - side_c_length**2)
        / (2 * side_a_length * side_b_length)
    )

    # Extract coordinates of points A, B, and C
    Ax, Ay = point_A[0], point_A[1]
    Bx, By = point_B[0], point_B[1]
    Cx, Cy = point_C[0], point_C[1]

    # Calculate the x and y components of the orthocenter
    x_numerator = (
        (side_a_length / math.cos(angle_A)) * Ax
        + (side_b_length / math.cos(angle_B)) * Bx
        + (side_c_length / math.cos(angle_C)) * Cx
    )
    y_numerator = (
        (side_a_length / math.cos(angle_A)) * Ay
        + (side_b_length / math.cos(angle_B)) * By
        + (side_c_length / math.cos(angle_C)) * Cy
    )
    denominator = (
        (side_a_length / math.cos(angle_A))
        + (side_b_length / math.cos(angle_B))
        + (side_c_length / math.cos(angle_C))
    )

    # Return the orthocenter as a NumPy array
    orthocenter = np.array([x_numerator / denominator, y_numerator / denominator, 0])

    return orthocenter


def calculate_side_lengths(
    point_A: np.array, point_B: np.array, point_C: np.array
) -> np.array:
    """
    Calculate the lengths of the sides opposite to vertices A, B, and C of the triangle.
    """
    side_a = Line(point_B, point_C).get_length()  # Side opposite to A
    side_b = Line(point_C, point_A).get_length()  # Side opposite to B
    side_c = Line(point_A, point_B).get_length()  # Side opposite to C
    return side_a, side_b, side_c


def calculate_angles(side_a, side_b, side_c):
    """
    Calculate the angles at each vertex of the triangle using the law of cosines.
    """
    angle_A = math.acos((side_b**2 + side_c**2 - side_a**2) / (2 * side_b * side_c))
    angle_B = math.acos((side_a**2 + side_c**2 - side_b**2) / (2 * side_a * side_c))
    angle_C = math.acos((side_a**2 + side_b**2 - side_c**2) / (2 * side_a * side_b))
    return angle_A, angle_B, angle_C


# Hàm tìm tâm đường tròn ngoại tiếp tam giác
def get_circumcenter(
    point_A: np.array, point_B: np.array, point_C: np.array
) -> np.array:
    """
    Calculate the circumcenter of a triangle given its vertices A, B, and C.
    """
    # Calculate side lengths and angles
    side_a, side_b, side_c = calculate_side_lengths(point_A, point_B, point_C)
    angle_A, angle_B, angle_C = calculate_angles(side_a, side_b, side_c)

    # Extract coordinates of the triangle vertices
    Ax, Ay = point_A[0], point_A[1]
    Bx, By = point_B[0], point_B[1]
    Cx, Cy = point_C[0], point_C[1]

    # Calculate the x and y components of the circumcenter
    x_numerator = (
        Ax * math.sin(2 * angle_A)
        + Bx * math.sin(2 * angle_B)
        + Cx * math.sin(2 * angle_C)
    )
    y_numerator = (
        Ay * math.sin(2 * angle_A)
        + By * math.sin(2 * angle_B)
        + Cy * math.sin(2 * angle_C)
    )
    denominator = math.sin(2 * angle_A) + math.sin(2 * angle_B) + math.sin(2 * angle_C)

    # Return the circumcenter as a NumPy array
    return np.array([x_numerator / denominator, y_numerator / denominator, 0])


# Hàm tìm bán kính đường tròn ngoại tiếp tam giác
def get_circumcenter_radius(point_A: np.array, point_B: np.array, point_C: np.array):
    """
    Calculate the radius of the circumcircle of a triangle given its vertices A, B, and C.
    """
    # Get circumcenter
    circumcenter = get_circumcenter(point_A, point_B, point_C)

    # Extract coordinates of point A
    Ax, Ay = point_A[0], point_A[1]

    # Calculate the radius (distance from circumcenter to vertex A)
    radius = math.sqrt((circumcenter[0] - Ax) ** 2 + (circumcenter[1] - Ay) ** 2)

    return radius


# Hàm vẽ phân giác trong và phân giác ngoài của hai đường thẳng cho trước
def get_angle_bisectors(line1: Line, line2: Line, length=5) -> tuple:
    """
    Returns two lines representing the internal and external angle bisectors of the angle between two lines.

    Parameters:
    - line1: The first Line object.
    - line2: The second Line object.
    - length: The length of the angle bisectors (default is 5 units).

    Returns:
    - A tuple of two Line objects: (internal_bisector, external_bisector).
    """
    # Get the unit vectors (direction vectors) of both lines
    dir1 = line1.get_unit_vector()
    dir2 = line2.get_unit_vector()

    # Đỉnh góc = giao điểm hai đường (sửa 2026-12-10: trước lấy trung điểm hai điểm đầu → phân giác lệch khỏi đỉnh);
    # hai đường song song thì giữ cách cũ.
    if abs(np.cross(dir1, dir2)[2]) > 1e-9:
        midpoint = get_lines_intersection(line1, line2)
    else:
        midpoint = (line1.get_start() + line2.get_start()) / 2

    # Internal angle bisector direction vector (normalize the sum of the direction vectors)
    internal_bisector_direction = (dir1 + dir2) / np.linalg.norm(dir1 + dir2)

    # External angle bisector direction vector (normalize the difference of the direction vectors)
    external_bisector_direction = (dir1 - dir2) / np.linalg.norm(dir1 - dir2)

    # Create the internal angle bisector line
    start_internal = midpoint - (internal_bisector_direction * length / 2)
    end_internal = midpoint + (internal_bisector_direction * length / 2)
    internal_bisector = Line(start_internal, end_internal, color=GREEN)

    # Create the external angle bisector line
    start_external = midpoint - (external_bisector_direction * length / 2)
    end_external = midpoint + (external_bisector_direction * length / 2)
    external_bisector = Line(start_external, end_external, color=RED)

    return internal_bisector, external_bisector


# Hàm tìm tâm đường tròn nội tiếp tam giác
def get_incenter(point_A: np.array, point_B: np.array, point_C: np.array):
    """
    Calculate the incenter of a triangle given its vertices A, B, and C.
    The incenter is the point where the angle bisectors of the triangle intersect.
    """
    # Calculate the lengths of the triangle's sides
    side_a, side_b, side_c = calculate_side_lengths(point_A, point_B, point_C)

    # Extract the coordinates of the triangle vertices
    Ax, Ay = point_A[0], point_A[1]
    Bx, By = point_B[0], point_B[1]
    Cx, Cy = point_C[0], point_C[1]

    # Calculate the coordinates of the incenter (weighted average of the vertices)
    x_incenter = (side_a * Ax + side_b * Bx + side_c * Cx) / (side_a + side_b + side_c)
    y_incenter = (side_a * Ay + side_b * By + side_c * Cy) / (side_a + side_b + side_c)

    # Return the incenter as a NumPy array
    return np.array([x_incenter, y_incenter, 0])


# Hàm tìm bán kính đường tròn nội tiếp tam giác
def get_incircle_radius(point_A: np.array, point_B: np.array, point_C: np.array):
    """
    Calculate the radius of the incircle of a triangle given its vertices A, B, and C.
    """
    # Calculate the lengths of the triangle's sides
    side_a, side_b, side_c = calculate_side_lengths(point_A, point_B, point_C)

    # Calculate the semi-perimeter of the triangle (half the perimeter)
    semi_perimeter = (side_a + side_b + side_c) / 2

    # Calculate the area of the triangle using Heron's formula
    area = math.sqrt(
        semi_perimeter
        * (semi_perimeter - side_a)
        * (semi_perimeter - side_b)
        * (semi_perimeter - side_c)
    )

    # Calculate the radius of the incircle
    radius_incircle = (2 * area) / (side_a + side_b + side_c)

    return radius_incircle


def calculate_semi_perimeter(side_a, side_b, side_c):
    """
    Calculate the semi-perimeter of the triangle.
    """
    return (side_a + side_b + side_c) / 2


# Hàm tìm 3 tâm đường tròn bàng tiếp tam giác
def get_excenter(point_A: np.array, point_B: np.array, point_C: np.array):
    """
    Calculate the excenters of a triangle given its vertices A, B, and C.
    Returns the three excenters as NumPy arrays.
    """
    # Calculate the side lengths
    side_a, side_b, side_c = calculate_side_lengths(point_A, point_B, point_C)

    # Extract the coordinates of the triangle's vertices
    Ax, Ay = point_A[0], point_A[1]
    Bx, By = point_B[0], point_B[1]
    Cx, Cy = point_C[0], point_C[1]

    # Calculate the coordinates of each excenter
    excenter_A_x = (-side_a * Ax + side_b * Bx + side_c * Cx) / (
        -side_a + side_b + side_c
    )
    excenter_A_y = (-side_a * Ay + side_b * By + side_c * Cy) / (
        -side_a + side_b + side_c
    )

    excenter_B_x = (side_a * Ax - side_b * Bx + side_c * Cx) / (
        side_a - side_b + side_c
    )
    excenter_B_y = (side_a * Ay - side_b * By + side_c * Cy) / (
        side_a - side_b + side_c
    )

    excenter_C_x = (side_a * Ax + side_b * Bx - side_c * Cx) / (
        side_a + side_b - side_c
    )
    excenter_C_y = (side_a * Ay + side_b * By - side_c * Cy) / (
        side_a + side_b - side_c
    )

    # Return the excenters as NumPy arrays
    excenter_A = np.array([excenter_A_x, excenter_A_y, 0])
    excenter_B = np.array([excenter_B_x, excenter_B_y, 0])
    excenter_C = np.array([excenter_C_x, excenter_C_y, 0])

    return excenter_A, excenter_B, excenter_C


# Hàm tìm 3 bán kinh đường tròn bàng tiếp tam giác
def get_excircle_radius(point_A: np.array, point_B: np.array, point_C: np.array):
    """
    Calculate the radii of the excircles of a triangle given its vertices A, B, and C.
    Returns the three excircle radii.
    """
    # Calculate the side lengths
    side_a, side_b, side_c = calculate_side_lengths(point_A, point_B, point_C)

    # Calculate the semi-perimeter
    semi_perimeter = calculate_semi_perimeter(side_a, side_b, side_c)

    # Calculate the area of the triangle using Heron's formula
    area = math.sqrt(
        semi_perimeter
        * (semi_perimeter - side_a)
        * (semi_perimeter - side_b)
        * (semi_perimeter - side_c)
    )

    # Calculate the radii of the excircles
    excircle_radius_A = 2 * area / (-side_a + side_b + side_c)
    excircle_radius_B = 2 * area / (side_a - side_b + side_c)
    excircle_radius_C = 2 * area / (side_a + side_b - side_c)

    return excircle_radius_A, excircle_radius_B, excircle_radius_C


SAI_SO = 1e-6  # so sánh khoảng cách (tiếp xúc) có sai số: số thực không bao giờ bằng nhau đúng


def ban_kinh(circle: Circle) -> float:
    """Bán kính THẬT của đường tròn (đúng cả sau .scale(); circle.radius thì không cập nhật)."""
    return circle.width / 2


# Hàm lấy một điểm trên đường tròn dựa vào góc cho trước
def get_point_on_circle(circle: Circle, angle: float) -> np.array:
    """
    Get the coordinates of a point on a Manim Circle based on an angle (0 = điểm bên PHẢI, ngược kim đồng hồ là dương).

    Parameters:
    - circle: A Manim Circle object.
    - angle: The angle in radians, đo như đường tròn lượng giác.

    Returns:
    - A numpy array [x, y, z] representing the coordinates of the point on the circle.
    """
    # Get the center and radius of the circle
    center = circle.get_center()
    radius = ban_kinh(circle)

    # Calculate the x and y coordinates using trigonometry
    x = center[0] + radius * np.cos(angle)
    y = center[1] + radius * np.sin(angle)

    # Return as a numpy array with z set to 0 for 2D
    return np.array([x, y, 0])


# Hàm tìm một điểm thuộc tiếp tuyển của đường tròn tại một điểm trên đường tròn
def get_tangent_direction_point(circle: Circle, point_on_circle: np.array) -> np.array:
    """
    Calculate the point on the tangent direction from a point on the circle.

    Args:
        circle: The circle object (Manim Circle).
        point_on_circle: A point on the circle (usually a Mobject).

    Returns:
        A point in the direction of the tangent to the circle at the given point.
    """
    # Get the center of the circle
    center_of_circle = circle.get_center()

    # Create a line from the point inside the circle to the center of the circle
    line_to_center = Line(point_on_circle, center_of_circle)

    # Rotate the line by 90 degrees (π/2 radians) around the point inside the circle to get the tangent direction
    tangent_direction_line = line_to_center.rotate(
        angle=PI / 2, about_point=point_on_circle
    )

    # Get a point on the tangent direction line (end of the line)
    tangent_point = tangent_direction_line.point_from_proportion(1)

    return tangent_point


# Hàm tìm hai tiếp điểm của hai tiếp tuyến vẽ từ một điểm ngoài đường tròn
def get_tangent_points_to_circle(
    circle: Circle, point_outside_circle: np.array
) -> list:
    """
    Calculate the points of tangency from a point outside the circle to the circle.

    Args:
        circle: The circle object (Manim Circle).
        point_outside_circle: A point outside the circle from which tangents are drawn.

    Returns:
        A list containing two points of tangency [tangent_point_1, tangent_point_2].
    """
    # Center of the circle
    center_of_circle = circle.get_center()

    # Radius of the circle
    radius = ban_kinh(circle)

    # Distance from the center of the circle to the external point
    distance_center_to_point = Line(center_of_circle, point_outside_circle).get_length()

    # Angle between the radius and the line from the center to the external point
    angle_between_radius_and_tangent = math.acos(radius / distance_center_to_point)

    # Calculate the first tangent point by rotating the line by +angle
    tangent_line_1 = Line(center_of_circle, point_outside_circle).rotate(
        angle=angle_between_radius_and_tangent, about_point=center_of_circle
    )
    tangent_point_1 = center_of_circle + radius * tangent_line_1.get_unit_vector()

    # Calculate the second tangent point by rotating the line by -angle
    tangent_line_2 = Line(center_of_circle, point_outside_circle).rotate(
        angle=-angle_between_radius_and_tangent, about_point=center_of_circle
    )
    tangent_point_2 = center_of_circle + radius * tangent_line_2.get_unit_vector()

    # Return the two tangent points as a list
    return [tangent_point_1, tangent_point_2]


# Hàm tìm giao điểm của đường thẳng và đường tròn
def get_line_circle_intersections(line: Line, circle: Circle) -> list:
    """
    Calculate the intersection points between a line and a circle.

    Args:
        line: The line object (Manim Line).
        circle: The circle object (Manim Circle).

    Returns:
        A list containing the intersection points, or the tangent point if the line is tangent to the circle.
        If the line does not intersect the circle, an empty list is returned.
    """
    # Get the center of the circle
    center_of_circle = circle.get_center()

    # Get the radius of the circle
    radius = ban_kinh(circle)

    # Calculate the projection of the circle's center onto the line
    projection_point = get_projection_on_line(center_of_circle, line)

    # Calculate the distance from the center of the circle to the projection point
    distance_center_to_projection = float(np.linalg.norm(projection_point - center_of_circle))

    # Check the relationship between the line and the circle (có sai số SAI_SO, sửa 2026-12-10)
    if distance_center_to_projection > radius + SAI_SO:
        # No intersection
        return []

    elif abs(distance_center_to_projection - radius) <= SAI_SO:
        # The line is tangent to the circle (one point of contact)
        return [projection_point]

    else:
        # The line intersects the circle at two points
        distance_projection_to_intersections = math.sqrt(
            radius**2 - distance_center_to_projection**2
        )

        # Calculate the two intersection points by moving along the line's direction
        intersection_1 = (
            projection_point
            + distance_projection_to_intersections * line.get_unit_vector()
        )
        intersection_2 = (
            projection_point
            - distance_projection_to_intersections * line.get_unit_vector()
        )

        return [intersection_1, intersection_2]


# Hàm tìm giao điểm của hai đường tròn
def get_circle_circle_intersections(circle_1: Circle, circle_2: Circle):
    """
    Calculate the intersection points between two circles.

    Args:
        circle_1: The first circle (Manim Circle).
        circle_2: The second circle (Manim Circle).

    Returns:
        A list containing two intersection points [A, B] or a single point [A, A] in case of tangency.
        If there are no intersections, an empty list is returned.
    """
    # Get the centers of the two circles
    center_circle_1 = circle_1.get_center()
    center_circle_2 = circle_2.get_center()

    # Get the radii of the two circles
    radius_1 = ban_kinh(circle_1)
    radius_2 = ban_kinh(circle_2)

    # Calculate the distance between the centers of the two circles
    distance_between_centers = float(np.linalg.norm(center_circle_2 - center_circle_1))

    # Check the intersection conditions (có sai số SAI_SO, sửa 2026-12-10)
    sum_of_radii = radius_1 + radius_2
    difference_of_radii = abs(radius_1 - radius_2)

    # If the distance is greater than the sum of the radii or smaller than their absolute difference, no intersection
    if (
        distance_between_centers > sum_of_radii + SAI_SO
        or distance_between_centers < difference_of_radii - SAI_SO
        or distance_between_centers < SAI_SO  # đồng tâm
    ):
        return []  # No intersection

    u = (center_circle_2 - center_circle_1) / distance_between_centers  # hướng O1 → O2

    # If the distance is equal to the sum or difference of the radii, the circles are tangent (one intersection)
    if (
        abs(distance_between_centers - sum_of_radii) <= SAI_SO
        or abs(distance_between_centers - difference_of_radii) <= SAI_SO
    ):
        # tiếp xúc trong mà O1 là đường tròn nhỏ: tiếp điểm nằm phía ngược hướng O1 → O2
        huong = -u if (radius_1 < radius_2 and abs(distance_between_centers - difference_of_radii) <= SAI_SO) else u
        tangent_point = center_circle_1 + radius_1 * huong
        return [tangent_point, tangent_point]  # Tangent, return the single point twice

    # Otherwise, the circles intersect at two points.
    # (sửa 2026-12-10: trước xoay CÙNG một Line hai lần → xoay +a rồi −a về chỗ cũ, giao điểm 2 sai)
    angle_to_intersection = math.acos(
        np.clip(
            (distance_between_centers**2 + radius_1**2 - radius_2**2)
            / (2 * distance_between_centers * radius_1),
            -1,
            1,
        )
    )
    v = np.array([-u[1], u[0], 0])  # vuông góc với O1O2
    c, s = math.cos(angle_to_intersection), math.sin(angle_to_intersection)
    intersection_1 = center_circle_1 + radius_1 * (c * u + s * v)
    intersection_2 = center_circle_1 + radius_1 * (c * u - s * v)
    return [intersection_1, intersection_2]


# ------------------------------------------------------------------------------------


# Lớp tạo điểm và tên điểm
class DotWithLabel(VGroup):
    def __init__(
        self,
        dot_position=ORIGIN,
        dot_radius=0.08,
        label_text="A",
        label_font_size=40,
        label_direction=UP,
        dot_color=WHITE,
        label_color=WHITE,
        label_offset=0.1,
        label_alignment="center",
        label_type="MathTex",  # Support for Tex, MathTex, Text, etc.
        **kwargs,
    ):
        super().__init__(**kwargs)

        # Create the dot with the given position, radius, and color
        self.dot = Dot(point=dot_position, radius=dot_radius, color=dot_color)

        # Choose the label type (Tex, MathTex, or plain Text)
        if label_type == "Tex":
            self.label = Tex(label_text, font_size=label_font_size, color=label_color)
        elif label_type == "MathTex":
            self.label = MathTex(
                label_text, font_size=label_font_size, color=label_color
            )
        elif label_type == "Text":
            self.label = Text(label_text, font_size=label_font_size, color=label_color)
        else:
            raise ValueError("Invalid label_type. Use 'Tex', 'MathTex', or 'Text'.")

        # Apply the label alignment and offset (for fine positioning)
        self.label.next_to(self.dot, label_direction, buff=label_offset)
        if label_alignment == "left":
            self.label.align_to(self.dot, LEFT)
        elif label_alignment == "right":
            self.label.align_to(self.dot, RIGHT)
        elif label_alignment == "top":
            self.label.align_to(self.dot, UP)
        elif label_alignment == "bottom":
            self.label.align_to(self.dot, DOWN)

        # Add the dot and label to the group
        self.add(self.dot, self.label)


# Lớp tạo đánh dấu đoạn thẳng bằng nhau
class EqualLineMarker(VGroup):
    def __init__(
        self, *lines, marker_style="1_tick", marker_length=0.2, color=WHITE, **kwargs
    ):
        """
        Creates equality markers for the given lines in different styles: 1 tick, 2 ticks, 3 ticks, or an "X".

        Parameters:
        - lines: A list of Manim Line objects where the markers should be placed.
        - marker_style: Choose between '1_tick', '2_ticks', '3_ticks', or 'X' for the marker style.
        - marker_length: The length of the perpendicular markers (default is 0.15).
        - color: The color of the markers (default is WHITE).
        """
        super().__init__(**kwargs)

        for line in lines:
            # Get the midpoint of the line
            midpoint = line.get_midpoint()

            # Calculate the unit vector along the line and perpendicular to the line
            line_direction = line.get_unit_vector()  # Along the line's direction
            perp_vector = np.array(
                [-line_direction[1], line_direction[0], 0]
            )  # Perpendicular to the line

            # Create the marker based on the style
            if marker_style == "1_tick":
                self.add(
                    self.create_tick_marker(midpoint, perp_vector, marker_length, color)
                )
            elif marker_style == "2_ticks":
                self.add(
                    *self.create_parallel_ticks(
                        midpoint,
                        line_direction,
                        perp_vector,
                        marker_length,
                        color,
                        num_ticks=2,
                    )
                )
            elif marker_style == "3_ticks":
                self.add(
                    *self.create_parallel_ticks(
                        midpoint,
                        line_direction,
                        perp_vector,
                        marker_length,
                        color,
                        num_ticks=3,
                    )
                )
            elif marker_style == "X":
                self.add(
                    self.create_x_marker(midpoint, line_direction, marker_length, color)
                )
            else:
                raise ValueError(
                    "Invalid marker_style. Choose between '1_tick', '2_ticks', '3_ticks', or 'X'."
                )

    def create_tick_marker(self, position, perp_vector, marker_length, color):
        """Create a single tick marker perpendicular to the line."""
        marker_start = position - (marker_length / 2) * perp_vector
        marker_end = position + (marker_length / 2) * perp_vector
        return Line(marker_start, marker_end, color=color, stroke_width=2)

    def create_parallel_ticks(
        self, midpoint, line_direction, perp_vector, marker_length, color, num_ticks
    ):
        """Create multiple parallel tick markers spaced along the direction of the line."""
        tick_spacing = (
            0.05  # Adjust this value to change the distance between the ticks
        )
        tick_lines = []

        # Create `num_ticks` parallel tick markers
        for i in range(num_ticks):
            # Offset each tick by a certain amount along the line direction (parallel to each other)
            offset = (i - (num_ticks - 1) / 2) * tick_spacing * line_direction
            tick_position = midpoint + offset  # Offset each tick along the line
            tick_lines.append(
                self.create_tick_marker(
                    tick_position, perp_vector, marker_length, color
                )
            )

        return tick_lines

    def create_x_marker(self, midpoint, line_direction, marker_length, color):
        """Create an X marker at the midpoint of the line."""
        perp_vector = np.array(
            [-line_direction[1], line_direction[0], 0]
        )  # Perpendicular vector
        diagonal_length = marker_length * 0.5

        # First diagonal of X
        diagonal_1_start = midpoint - diagonal_length * (line_direction + perp_vector)
        diagonal_1_end = midpoint + diagonal_length * (line_direction + perp_vector)
        diagonal_1 = Line(diagonal_1_start, diagonal_1_end, color=color, stroke_width=2)

        # Second diagonal of X (opposite direction)
        diagonal_2_start = midpoint - diagonal_length * (line_direction - perp_vector)
        diagonal_2_end = midpoint + diagonal_length * (line_direction - perp_vector)
        diagonal_2 = Line(diagonal_2_start, diagonal_2_end, color=color, stroke_width=2)

        return VGroup(diagonal_1, diagonal_2)


# Lớp vẽ bảng giá trị hàm số bậc nhất
class LinearValueTable(VGroup):
    def __init__(self, a, b, x_values, **kwargs):
        """
        Creates a MathTable representing a linear function y = ax + b for two x values.

        Parameters:
        - a: The slope of the linear function y = ax + b.
        - b: The intercept of the linear function y = ax + b.
        - x_values: A list containing two x values [x1, x2] to evaluate the function.
        """
        super().__init__(**kwargs)

        # Extract the x values
        x1, x2 = x_values

        # Define the function expressions for f(x1) and f(x2)
        f_x1 = a * x1 + b
        f_x2 = a * x2 + b

        # Create the MathTable
        self.table = MathTable(
            [["x", f"{x1}", f"{x2}"], [f"f(x) = {a}x + {b}", f"{f_x1}", f"{f_x2}"]],
            include_outer_lines=False,
            v_buff=0.5,
            h_buff=1,
            element_to_mobject_config={"font_size": 50},
        )

        # Add the table to the VGroup
        self.add(self.table)


# Lớp vẽ bảng giá trị hàm số bậc hai
class QuadraticValueTable(VGroup):
    def __init__(self, a, b, c, x_values, **kwargs):
        """
        Creates a MathTable representing a quadratic function y = ax^2 + bx + c for five x values.

        Parameters:
        - a: The coefficient of x^2 in the quadratic function y = ax^2 + bx + c.
        - b: The coefficient of x in the quadratic function y = ax^2 + bx + c.
        - c: The constant term in the quadratic function y = ax^2 + bx + c.
        - x_values: A list containing five x values [x1, x2, x3, x4, x5] to evaluate the function.
        """
        super().__init__(**kwargs)

        # Extract the x values
        x1, x2, x3, x4, x5 = x_values

        # Define the function expressions for f(x1) to f(x5)
        f_x1 = a * x1**2 + b * x1 + c
        f_x2 = a * x2**2 + b * x2 + c
        f_x3 = a * x3**2 + b * x3 + c
        f_x4 = a * x4**2 + b * x4 + c
        f_x5 = a * x5**2 + b * x5 + c

        # Create the MathTable
        self.table = MathTable(
            [
                ["x", f"{x1}", f"{x2}", f"{x3}", f"{x4}", f"{x5}"],
                [
                    f"f(x) = {a}x^2 + {b}x+{c}",
                    f"{f_x1}",
                    f"{f_x2}",
                    f"{f_x3}",
                    f"{f_x4}",
                    f"{f_x5}",
                ],
            ],
            include_outer_lines=False,
            v_buff=0.5,
            h_buff=1,
            element_to_mobject_config={"font_size": 50},
        )

        # Add the table to the VGroup
        self.add(self.table)


# Lớp trả về nổi bật đa giác
class create_polygon(Polygon):
    def __init__(
        self,
        pA,
        pB,
        pC,
        fill_opacity=0.15,
        stroke_width=4,
        ratio=1,
        stroke_color=WHITE,
        **kwargs,
    ):
        incenter_ABC = get_incenter(pA, pB, pC)
        points = [
            get_divided_point(incenter_ABC, pA, ratio),
            get_divided_point(incenter_ABC, pB, ratio),
            get_divided_point(incenter_ABC, pC, ratio),
        ]
        super().__init__(
            *points,
            stroke_width=stroke_width,
            fill_opacity=fill_opacity,
            stroke_color=stroke_color,
            **kwargs,
        )


# Lớp trả về góc và phần hình quạt của góc đó
class AngleWithSector(VGroup):
    def __init__(
        self,
        line1: Line,
        line2: Line,
        color=WHITE,
        radius=0.5,
        arc_center=None,
        length_line=0.15,
        width_line=3,
        opacity=0.5,
        width=4,
        style=1,
        **kwargs,
    ):
        super().__init__(**kwargs)
        if arc_center is None:
            arc_center = get_lines_intersection(line1, line2)

        if arc_center is None:
            raise ValueError("Hai đoạn thẳng không cắt nhau! Hãy cung cấp arc_center.")
        angle = Angle(line1, line2, radius=radius, color=color, stroke_width=width)
        angle_value = angle.get_value()
        sector = Sector(
            arc_center=arc_center,
            inner_radius=0,  # Điều chỉnh bán kính
            outer_radius=radius,
            start_angle=line1.get_angle(),
            angle=angle_value,
            color=color,
            fill_opacity=opacity,
        )
        angle_1 = Angle(
            line1, line2, radius=radius - 0.1, color=color, stroke_width=width
        )
        angle_2 = Angle(
            line1, line2, radius=radius - 0.2, color=color, stroke_width=width
        )
        line_unit = Line(arc_center, angle.point_from_proportion(0.5)).get_unit_vector()
        tick = Line(
            angle.point_from_proportion(0.5) + line_unit * length_line,
            angle.point_from_proportion(0.5) - line_unit * length_line,
            stroke_color=color,
            stroke_width=width_line,
        )
        if style == 1:
            self.add(angle, sector)
        elif style == 2:
            self.add(angle, angle_1, sector)
        elif style == 3:
            self.add(angle, angle_1, angle_2, sector)
        elif style == 4:
            self.add(angle, sector, tick)
        elif style == 5:
            self.add(angle, angle_1, sector, tick)
        else:
            raise ValueError("Chọn style là 1, 2, 3, 4 hoặc 5")


# Lớp hàm nổi bật arc
class ArcWithColor(VMobject):
    def __init__(
        self,
        point_1: np.array,
        point_2: np.array,
        point_3: np.array,
        width=4,
        color=WHITE,
        **kwargs,
    ):
        super().__init__(**kwargs)
        line1 = Line(point_1, point_2)
        line2 = Line(point_1, point_3)
        try:
            angle_value = Angle(line1, line2).get_value()
        except ValueError:
            # Nếu hai đường song song, đặt góc nhỏ mặc định (ví dụ: 10 độ)
            angle_value = 180 * DEGREES
        arc = Arc(
            radius=np.linalg.norm(point_1 - point_2),
            start_angle=line1.get_angle(),
            angle=angle_value,
            stroke_width=width,
            stroke_color=color,
        ).move_arc_center_to(point_1)
        self.add(arc)


# Lớp tạo hình elip có nét đứt
class EllipseWithDash(VGroup):
    def __init__(
        self,
        width=3,
        height=0.5,
        color_border=WHITE,
        color_inside=BLUE,
        opacity=1,
        stroke_width=3,
        num_dashs=10,
        **kwargs,
    ):
        super().__init__(**kwargs)
        a = width / 2
        b = height / 2

        def ellipse_func(t):
            return np.array([a * np.cos(t), b * np.sin(t), 0])

        elip = ParametricFunction(
            ellipse_func,
            t_range=[0, TAU],
            fill_color=color_inside,
            fill_opacity=opacity,
            stroke_width=0,
        )
        # Nửa trên liền nét (từ 0 đến π)
        solid_half = ParametricFunction(
            ellipse_func,
            t_range=[PI, TAU],
            color=color_border,
            stroke_width=stroke_width,
        )

        # Nửa dưới nét đứt (từ π đến 2π)
        dashed_half = DashedVMobject(
            ParametricFunction(
                ellipse_func,
                t_range=[0, PI],
                color=color_border,
                stroke_width=stroke_width,
            ),
            num_dashes=num_dashs,
        )
        self.add(elip, solid_half, dashed_half)


# Lớp tạo sơ đồ phân tích đi lên
class Diagram(VGroup):
    def __init__(
        self,
        obj: VMobject,
        style=1,
        length_arrow1=0.5,
        length_arrow2=0.3,
        length_arrow3=0.3,
        length_arrow4=0.3,
        length_line1=2,
        length_line2=2,
        **kwargs,
    ):
        super().__init__(**kwargs)
        mid_UP_tex_1 = (obj.get_corner(UL) + obj.get_corner(UR)) / 2
        mid_BOT_edge_tex_1 = (obj.get_corner(DL) + obj.get_corner(DR)) / 2
        unit_vector = Line(mid_UP_tex_1, mid_BOT_edge_tex_1).get_unit_vector()
        perp_vector = np.array([-unit_vector[1], unit_vector[0], 0])
        arrow_1 = Arrow(
            mid_BOT_edge_tex_1 + unit_vector * length_arrow1,
            mid_BOT_edge_tex_1 + unit_vector * 0.1,
            buff=0,
            stroke_width=2,
            tip_length=0.1,
        )
        line_1 = Line(
            arrow_1.get_start(),
            arrow_1.get_start() - perp_vector * length_line1,
            stroke_width=2,
        )
        line_2 = Line(
            arrow_1.get_start(),
            arrow_1.get_start() + perp_vector * length_line2,
            stroke_width=2,
        )
        arrow_4 = Line(
            line_2.get_end() + unit_vector * length_arrow2,
            line_2.get_end(),
            buff=0,
            stroke_width=2,
        )
        arrow_3 = Line(
            arrow_1.get_start(),
            arrow_1.get_start() + unit_vector * length_arrow3,
            buff=0,
            stroke_width=2,
        )
        arrow_2 = Line(
            line_1.get_end() + unit_vector * length_arrow4,
            line_1.get_end(),
            buff=0,
            stroke_width=2,
        )
        if style == 1:
            self.add(arrow_1)
        elif style == 2:
            self.add(arrow_1, line_1, line_2, arrow_2, arrow_4)
        elif style == 3:
            self.add(arrow_1, line_1, line_2, arrow_2, arrow_3, arrow_4)
        else:
            raise ValueError("Invalid marker_style. Choose between '1', '2', or '3'")


# Lớp tạo đánh dấu song song
class ParallelMaker(VGroup):
    def __init__(
        self,
        line,
        length_marker=0.1,
        width_marker=0.2,
        stroke_width=4,
        stroke_color=WHITE,
        pos=0.5,
        **kwargs,
    ):
        super().__init__(**kwargs)
        pos_line = line.point_from_proportion(pos)
        unit_vector = line.get_unit_vector()
        perp_vector = np.array([-unit_vector[1], unit_vector[0], 0])
        pos_1 = pos_line - width_marker * unit_vector + perp_vector * length_marker
        pos_2 = pos_line - width_marker * unit_vector - perp_vector * length_marker
        line_1 = Line(
            pos_1, pos_line, stroke_width=stroke_width, stroke_color=stroke_color
        )
        line_2 = Line(
            pos_2, pos_line, stroke_width=stroke_width, stroke_color=stroke_color
        )
        self.add(line_1, line_2)


class AngleWithSector1(VGroup):
    def __init__(
        self,
        line1: Line,
        line2: Line,
        color=WHITE,
        radius=0.5,
        arc_center=None,
        length_line=0.15,
        width_line=3,
        opacity=0.5,
        width=4,
        style=1,
        **kwargs,
    ):
        super().__init__(**kwargs)
        if arc_center is None:
            arc_center = get_lines_intersection(line1, line2)

        try:
            angle_value = Angle(line1, line2).get_value()
        except ValueError:
            # Nếu hai đường song song, đặt góc nhỏ mặc định (ví dụ: 10 độ)
            angle_value = 180 * DEGREES
        arc = Arc(
            radius=radius,
            start_angle=line1.get_angle(),
            angle=angle_value,
            stroke_width=width,
            stroke_color=color,
        ).move_arc_center_to(arc_center)
        sector = Sector(
            arc_center=arc_center,
            inner_radius=0,  # Điều chỉnh bán kính
            outer_radius=radius,
            start_angle=line1.get_angle(),
            angle=angle_value,
            color=color,
            fill_opacity=opacity,
        )
        self.add(arc, sector)
