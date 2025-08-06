import { useState } from 'react';
import axios from 'axios';

const FeePayment = () => {
    const [formData, setFormData] = useState({
        student_name: '',
        student_class: '',
        amount: ''
    });

    const handleChange = (e) => {
        setFormData({...formData, [e.target.name]: e.target.value});
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        const { data: order } = await axios.post('http://localhost:8000/api/create-order', formData);

        const options = {
            key: "your_key_here",
            amount: order.amount,
            currency: "INR",
            name: "School Fee",
            order_id: order.id,
            handler: async function (response) {
                await axios.post("http://localhost:8000/api/save-fee", formData);
                alert("Payment Successful");
            },
            prefill: {
                name: formData.student_name
            }
        };

        const rzp = new window.Razorpay(options);
        rzp.open();
    };

    return (
        <form onSubmit={handleSubmit}>
            <input name="student_name" placeholder="Name" onChange={handleChange} />
            <input name="student_class" placeholder="Class" onChange={handleChange} />
            <input name="amount" type="number" placeholder="Amount" onChange={handleChange} />
            <button type="submit">Pay</button>
        </form>
    );
};

export default FeePayment;
