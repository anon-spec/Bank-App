import { useEffect, useState } from "react";
import api from "../api";


// Authorization page should allow authorized people view accounts tied to customer, this includes customer and admins


const ViewAccounts = () => {
	const [accounts, setAccounts] = useState([]);
	const [lookupId, setLookupId] = useState("");
	const [accountDetail, setAccountDetail] = useState(null);
	// Account creation is intentionally disabled for now.
	// const [newAccount, setNewAccount] = useState({ customer_id: "", account_type: "c", balance: "0" });
	const [editAccount, setEditAccount] = useState({ owner_name: "", balance: "0" });
	const [loading, setLoading] = useState(true);
	const [error, setError] = useState("");
	const [statusMessage, setStatusMessage] = useState("");

	const fetchAccounts = async () => {
		try {
			setLoading(true);
			const response = await api.get("/accounts");
			setAccounts(response.data);
		} catch (requestError) {
			setError("Unable to load accounts. Confirm backend is running on port 8000.");
		} finally {
			setLoading(false);
		}
	};

	useEffect(() => {
		fetchAccounts();
	}, []);

	const loadAccountDetails = async (accountNumber) => {
		try {
			setError("");
			const response = await api.get(`/accounts/${accountNumber}`);
			setAccountDetail(response.data);
			setEditAccount({
				owner_name: response.data.owner_name || "",
				balance: String(response.data.balance),
			});
		} catch (requestError) {
			setAccountDetail(null);
			setError("Account not found.");
		}
	};

	const handleLookup = async (event) => {
		event.preventDefault();
		if (!lookupId.trim()) {
			setError("Enter an account number to search.");
			return;
		}

		await loadAccountDetails(lookupId.trim());
	};

	/*
	const handleCreateAccount = async (event) => {
		event.preventDefault();
		setError("");
		setStatusMessage("");

		if (!newAccount.customer_id.trim()) {
			setError("Customer ID is required to create an account.");
			return;
		}

		const parsedBalance = Number(newAccount.balance);
		if (Number.isNaN(parsedBalance)) {
			setError("Balance must be a valid number.");
			return;
		}

		try {
			const response = await api.post(`/customers/${newAccount.customer_id.trim()}/accounts`, {
				account_type: newAccount.account_type,
				balance: parsedBalance,
			});
			setStatusMessage(`Account created: ${response.data.account_number}`);
			setAccountDetail(response.data);
			setEditAccount({
				owner_name: response.data.owner_name || "",
				balance: String(response.data.balance),
			});
			setNewAccount({ customer_id: "", account_type: "c", balance: "0" });
			await fetchAccounts();
		} catch (requestError) {
			setError("Unable to create account. Confirm customer ID and account type.");
		}
	};
	*/

	const handleUpdateAccount = async (event) => {
		event.preventDefault();
		setError("");
		setStatusMessage("");

		if (!accountDetail) {
			setError("Load an account before updating.");
			return;
		}

		const parsedBalance = Number(editAccount.balance);
		if (Number.isNaN(parsedBalance)) {
			setError("Balance must be a valid number.");
			return;
		}

		try {
			const response = await api.patch(`/accounts/${accountDetail.account_number}`, {
				owner_name: editAccount.owner_name,
				balance: parsedBalance,
			});
			setAccountDetail(response.data);
			setEditAccount({
				owner_name: response.data.owner_name || "",
				balance: String(response.data.balance),
			});
			setStatusMessage(`Account updated: ${response.data.account_number}`);
			await fetchAccounts();
		} catch (requestError) {
			setError("Unable to update account. Verify values and try again.");
		}
	};

	if (loading) {
		return <section className="data-card">Loading accounts...</section>;
	}

	return (
		<section className="data-card" aria-label="accounts page">
			<h2>View Accounts</h2>
			<p className="data-caption">Read-only account list loaded from backend GET /accounts.</p>

			{/*
			<form className="create-form" onSubmit={handleCreateAccount}>
				<h3>Create Account</h3>
				<label htmlFor="create-customer-id">Customer ID</label>
				<input
					id="create-customer-id"
					type="text"
					value={newAccount.customer_id}
					onChange={(event) =>
						setNewAccount((prev) => ({ ...prev, customer_id: event.target.value }))
					}
					placeholder="Enter customer id"
				/>

				<label htmlFor="create-account-type">Account Type</label>
				<select
					id="create-account-type"
					value={newAccount.account_type}
					onChange={(event) =>
						setNewAccount((prev) => ({ ...prev, account_type: event.target.value }))
					}
				>
					<option value="c">Checking (c)</option>
					<option value="s">Savings (s)</option>
				</select>

				<label htmlFor="create-balance">Initial Balance</label>
				<input
					id="create-balance"
					type="number"
					step="0.01"
					value={newAccount.balance}
					onChange={(event) =>
						setNewAccount((prev) => ({ ...prev, balance: event.target.value }))
					}
					placeholder="0.00"
				/>

				<button type="submit">Create Account</button>
			</form>
			*/}

			<button type="button" className="table-button" onClick={fetchAccounts}>
				Refresh Accounts
			</button>

			<form className="lookup-form" onSubmit={handleLookup}>
				<label htmlFor="account-number">Account Number</label>
				<input
					id="account-number"
					type="text"
					value={lookupId}
					onChange={(event) => setLookupId(event.target.value)}
					placeholder="Enter account number"
				/>
				<button type="submit">Find Account</button>
			</form>

			{error ? <p className="error-text">{error}</p> : null}
			{statusMessage ? <p className="success-text">{statusMessage}</p> : null}

			<div className="table-wrap">
				<table>
					<thead>
						<tr>
							<th>Account Number</th>
							<th>Customer ID</th>
							<th>Owner Name</th>
							<th>Balance</th>
							<th>Action</th>
						</tr>
					</thead>
					<tbody>
						{accounts.map((item) => (
							<tr key={item.account_number}>
								<td>{item.account_number}</td>
								<td>{item.customer_id}</td>
								<td>{item.owner_name || "N/A"}</td>
								<td>${item.balance.toFixed(2)}</td>
								<td>
									<button
										type="button"
										className="table-button"
										onClick={() => loadAccountDetails(item.account_number)}
									>
										Edit/View
									</button>
								</td>
							</tr>
						))}
					</tbody>
				</table>
			</div>

			{accountDetail ? (
				<article className="detail-panel">
					<h3>Account Lookup Result</h3>
					<p>
						<strong>Account Number:</strong> {accountDetail.account_number}
					</p>
					<p>
						<strong>Customer ID:</strong> {accountDetail.customer_id}
					</p>
					<p>
						<strong>Owner:</strong> {accountDetail.owner_name || "N/A"}
					</p>
					<p>
						<strong>Balance:</strong> ${accountDetail.balance.toFixed(2)}
					</p>

					<form className="create-form" onSubmit={handleUpdateAccount}>
						<h4>Edit Account</h4>
						<label htmlFor="edit-owner-name">Owner Name</label>
						<input
							id="edit-owner-name"
							type="text"
							value={editAccount.owner_name}
							onChange={(event) =>
								setEditAccount((prev) => ({ ...prev, owner_name: event.target.value }))
							}
						/>

						<label htmlFor="edit-account-balance">Balance</label>
						<input
							id="edit-account-balance"
							type="number"
							step="0.01"
							value={editAccount.balance}
							onChange={(event) =>
								setEditAccount((prev) => ({ ...prev, balance: event.target.value }))
							}
						/>

						<button type="submit">Update Account</button>
					</form>
				</article>
			) : null}
		</section>
	);
};

export default ViewAccounts;