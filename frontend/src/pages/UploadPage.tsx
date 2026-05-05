import UploadForm from "../components/UploadForm";

export default function UploadPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold mb-1">Upload Document</h1>
        <p className="text-sm text-gray-500">
          Documents are indexed asynchronously. They'll be searchable within seconds after upload.
        </p>
      </div>
      <UploadForm />
    </div>
  );
}
