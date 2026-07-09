from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    certificate = ""

    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]

        certificate = f"""
        <div class="certificate">
            <h1>CERTIFICATE</h1>
            <h3>This Certificate is Proudly Presented To</h3>
            <h2>{name}</h2>
            <p>For Successfully Completing</p>
            <h2>{course}</h2>
            <h3>Indradeep Infotech, Satara</h3>
        </div>
        """

    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <title>Certificate Generator</title>
    <style>
        body{
            font-family: Arial, sans-serif;
            background:#f2f2f2;
            text-align:center;
        }

        form{
            background:white;
            width:350px;
            margin:auto;
            padding:20px;
            border-radius:10px;
            box-shadow:0 0 10px gray;
        }

        input, button{
            width:90%;
            padding:10px;
            margin:8px;
        }

        button{
            background:green;
            color:white;
            border:none;
            cursor:pointer;
        }

        button:hover{
            background:darkgreen;
        }

        .certificate{
            margin:30px auto;
            padding:20px;
            width:700px;
            background:#fff8dc;
            border:8px solid goldenrod;
            border-radius:10px;
        }
    </style>

    <script>
        function validate(){
            let name = document.getElementById("name").value;

            if(name.trim() == ""){
                alert("Enter Student Name");
                return false;
            }

            return true;
        }
    </script>
</head>

<body>

<h2>Certificate Generator</h2>

<form method="POST" onsubmit="return validate()">
    <input
        type="text"
        id="name"
        name="name"
        placeholder="Student Name"
        required>

    <input
        type="text"
        name="course"
        placeholder="Course Name"
        required>

    <button type="submit">Generate Certificate</button>
</form>

{{ certificate|safe }}

</body>
</html>
""", certificate=certificate)

if __name__ == "__main__":
    app.run(debug=True)
