fetch('/api/student')
    .then(response => response.json())
    .then(data => {
        const tbody = document.getElementById('student-table-body');
        tbody.innerHTML = ''; // Clear any loading text
        data.forEach(student => {
            const row = `
            <tr>
                <td> ${student.first_name} ${student.last_name}</td>
                <td> ${student.check_in_time}</td>
            </tr>
            `;
            tbody.innerHTML += row;
        });
    })
    .catch(error => console.error('Error fetching student data:', error));
