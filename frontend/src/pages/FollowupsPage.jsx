import { DataTable } from "../components/DataTable.jsx";
import { RecordForm } from "../components/RecordForm.jsx";
import { StatusBadge } from "../components/StatusBadge.jsx";
import { useAppData } from "../context/AppContext.jsx";
import { followupFields } from "../modules/forms.js";

function RatingStars({ value }) {
  return (
    <span className="rating-stars">
      {"★".repeat(value)}{"☆".repeat(5 - value)}
    </span>
  );
}

const columns = [
  { key: "project_name", label: "Project" },
  { key: "customer_name", label: "Customer" },
  { key: "rating", label: "Rating", render: (row) => <RatingStars value={row.rating} /> },
  { key: "problem_category", label: "Problem", render: (row) => <StatusBadge value={row.problem_category} /> },
  { key: "reviewer", label: "Reviewer" },
  { key: "review_date", label: "Review date" },
  { key: "content", label: "Feedback" },
];

export function FollowupsPage() {
  const { followups, createRecord } = useAppData();

  return (
    <div className="page-stack">
      <RecordForm
        title="Add follow-up"
        fields={followupFields}
        onSubmit={(payload) => createRecord("followups", payload)}
      />
      <section className="panel">
        <div className="section-heading">
          <h2>Satisfaction Follow-ups</h2>
          <span>{followups.filter((item) => item.problem_category !== "none").length} with issues</span>
        </div>
        <DataTable columns={columns} rows={followups} />
      </section>
    </div>
  );
}
