import { useEffect, useState } from "react";
import api from "../api";

// Page which should be accessible by admin only (Would handle after fixing login issues)

const ViewCustomers = () => {
	const [customers, setCustomers] = useState([]);
	const [selectedCustomer, setSelectedCustomer] = useState(null);
	const [newCustomer, setNewCustomer] = useState({ email: "", password: "", legal_name: "" });
	const [editCustomer, setEditCustomer] = useState({ email: "", legal_name: "", password: "" });
	const [loading, setLoading] = useState(true);
	const [error, setError] = useState("");
	const [statusMessage, setStatusMessage] = useState("");

	const fetchCustomers = async () => {
		try {
			setLoading(true);
			const response = await api.get("/customers");
			setCustomers(response.data);
		} catch (requestError) {
			const backendDetail = requestError?.response?.data?.detail;
			const networkDetail = requestError?.message;
			setError(
				`Unable to load customers. ${backendDetail || networkDetail || "Confirm backend is running on port 8000."}`
			);
		} finally {
			setLoading(false);
		}
	};

	useEffect(() => {
		fetchCustomers();
	}, []);

	const loadCustomerDetails = async (customerId) => {
		try {
			setError("");
			const response = await api.get(`/customers/${customerId}`);
			setSelectedCustomer(response.data);
			setEditCustomer({
				email: response.data.email,
				legal_name: response.data.legal_name,
				password: "",
			});
		} catch (requestError) {
			setError("Unable to load selected customer details.");
		}
	};

	const handleCustomerCreate = async (event) => {
		event.preventDefault();
		setError("");
		setStatusMessage("");

		if (!newCustomer.email || !newCustomer.password || !newCustomer.legal_name) {
			setError("Email, password, and legal name are required.");
			return;
		}

		try {
			const response = await api.post("/customers", newCustomer);
			setStatusMessage(`Customer created: ${response.data.customer_id}`);
			setNewCustomer({ email: "", password: "", legal_name: "" });
			await fetchCustomers();
		} catch (requestError) {
			setError("Unable to create customer. Verify input format and backend status.");
		}
	};

	const handleCustomerEdit = async (event) => {
		event.preventDefault();
		setError("");
		setStatusMessage("");

		if (!selectedCustomer) {
			setError("Select a customer before editing.");
			return;
		}

		if (!editCustomer.email || !editCustomer.legal_name) {
			setError("Email and legal name cannot be empty.");
			return;
		}

		try {
			const payload = {
				email: editCustomer.email,
				legal_name: editCustomer.legal_name,
			};

			if (editCustomer.password.trim()) {
				payload.password = editCustomer.password;
			}

			const response = await api.patch(`/customers/${selectedCustomer.customer_id}`, payload);
			setSelectedCustomer(response.data);
			setEditCustomer((prev) => ({ ...prev, password: "" }));
			setStatusMessage(`Customer updated: ${response.data.customer_id}`);
			await fetchCustomers();
		} catch (requestError) {
			setError("Unable to update customer. Verify input values.");
		}
	};

	if (loading) {
		return <section className="data-card">Loading customers...</section>;
	}

	return (
		<section className="data-card" aria-label="customers page">
			<h2>View Customers</h2>
			<p className="data-caption">Admin view of all customers from GET /customers.</p>
            {/**
			<form className="create-form" onSubmit={handleCustomerCreate}>
				<h3>Create Customer</h3>
				<label htmlFor="customer-email">Email</label>
				<input
					id="customer-email"
					type="email"
					value={newCustomer.email}
					onChange={(event) =>
						setNewCustomer((prev) => ({ ...prev, email: event.target.value }))
					}
					placeholder="name@example.com"
				/>

				<label htmlFor="customer-password">Password</label>
				<input
					id="customer-password"
					type="password"
					value={newCustomer.password}
					onChange={(event) =>
						setNewCustomer((prev) => ({ ...prev, password: event.target.value }))
					}
					placeholder="Enter password"
				/>

				<label htmlFor="customer-name">Legal Name</label>
				<input
					id="customer-name"
					type="text"
					value={newCustomer.legal_name}
					onChange={(event) =>
						setNewCustomer((prev) => ({ ...prev, legal_name: event.target.value }))
					}
					placeholder="Jane Doe"
				/>

				<button type="submit">Create Customer</button>
			</form>
            */}
			{error ? <p className="error-text">{error}</p> : null}
			{statusMessage ? <p className="success-text">{statusMessage}</p> : null}

			{customers.length === 0 ? (
				<p>No customers found.</p>
			) : (
				<div className="table-wrap">
					<table>
						<thead>
							<tr>
								<th>Customer ID</th>
								<th>Email</th>
								<th>Legal Name</th>
								<th>Accounts</th>
								<th>Action</th>
							</tr>
						</thead>
						<tbody>
							{customers.map((item) => (
								<tr key={item.customer_id}>
									<td>{item.customer_id}</td>
									<td>{item.email}</td>
									<td>{item.legal_name}</td>
									<td>{item.accounts?.length ?? 0}</td>
									<td>
										<button
											type="button"
											className="table-button"
											onClick={() => loadCustomerDetails(item.customer_id)}
										>
											View Details
										</button>
									</td>
								</tr>
							))}
						</tbody>
					</table>
				</div>
			)}

			{selectedCustomer ? (
				<article className="detail-panel">
					<h3>Selected Customer</h3>
					<p>
						<strong>ID:</strong> {selectedCustomer.customer_id}
					</p>
					<p>
						<strong>Email:</strong> {selectedCustomer.email}
					</p>
					<p>
						<strong>Legal Name:</strong> {selectedCustomer.legal_name}
					</p>
					<h4>Accounts</h4>
					{selectedCustomer.accounts?.length ? (
						<ul>
							{selectedCustomer.accounts.map((account) => (
								<li key={account.account_number}>
									{account.account_number} - ${account.balance.toFixed(2)}
								</li>
							))}
						</ul>
					) : (
						<p>This customer has no accounts.</p>
					)}

					<form className="create-form" onSubmit={handleCustomerEdit}>
						<h4>Edit Customer</h4>
						<label htmlFor="edit-customer-email">Email</label>
						<input
							id="edit-customer-email"
							type="email"
							value={editCustomer.email}
							onChange={(event) =>
								setEditCustomer((prev) => ({ ...prev, email: event.target.value }))
							}
						/>

						<label htmlFor="edit-customer-legal-name">Legal Name</label>
						<input
							id="edit-customer-legal-name"
							type="text"
							value={editCustomer.legal_name}
							onChange={(event) =>
								setEditCustomer((prev) => ({ ...prev, legal_name: event.target.value }))
							}
						/>

						<label htmlFor="edit-customer-password">New Password (Optional)</label>
						<input
							id="edit-customer-password"
							type="password"
							value={editCustomer.password}
							onChange={(event) =>
								setEditCustomer((prev) => ({ ...prev, password: event.target.value }))
							}
						/>

						<button type="submit">Update Customer</button>
					</form>
				</article>
			) : null}
		</section>
	);
};

export default ViewCustomers;
